import polars as pl
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from chemical_mapping import mapping


# Get the path to the CIP data
data_path = st.secrets['CIP_DATA_FILE']
# Open the dataset
df = pl.read_parquet(data_path)
n_samples_raw = len(df)

st.write('# CIP Database')
st.write("""Summary statistics for the UK Water Industry Research Chemical
Investigation Programme (CIP) dataset. The dataset has been parsed to remove
rows with null units, except for pH measurements, where all units have been
set to null. Chemical names have been parsed to remove duplicates. You can
use the following filters to further parse the dataset:""")

# Global filter options
with st.container(border=True):
    c1, c2 = st.columns([2, 1], vertical_alignment='center')
    help = """Some samples have dates that are likely incorrect, e.g. in 1999-2002.
    These are probably errors in the dataset, but you can opt to include them
    as they may still be useful for some analyses."""
    include_incorrect_dates = c1.toggle('Include samples with incorrect dates',
                                        False,
                                        help=help)
    help = """Include samples that are flagged as "below minimum reading" in
    the dataset."""
    include_below_LOD = c1.toggle('Include samples below minimum reading',
                                  False,
                                  help=help)
    minimum_n_samples = c2.number_input('Minimum number of samples per determinand',
                                        min_value=1)

# Parsing the dataset. First, mapping chemical names
df = df.with_columns(
    pl.col('NameDeterminandName').replace(mapping)
)
# Removing rows with null units, except pH where we convert all units to null
# (because they are often incorrectly specified in the dataset)
df = df.filter(
    (pl.col('NameDeterminandName') == 'pH') |
    (pl.col('UnitsName').is_not_null())
)
df = df.with_columns(
    pl.when(pl.col('NameDeterminandName') == 'pH')
    .then(None)
    .otherwise(pl.col('UnitsName'))
    .alias('UnitsName')
)
# If we've been asked to remove samples with incorrect dates, do so
if not include_incorrect_dates:
    df = df.filter(pl.col('SampleDateTime').dt.year() > 2001)
# Filter to determinands with at least the specified number of samples
df = df.filter(
    pl.len().over('NameDeterminandName') >= minimum_n_samples
)
# If asked, filter out samples below the limit of detection
if not include_below_LOD:
    df = df.filter(pl.col('BelowMinReading') == "No")

# Calculate some metrics
n_samples = len(df)
n_determinands = df['NameDeterminandName'].n_unique()
n_wwtps = df['TreatmentPlant'].n_unique()
determinand_counts = df['NameDeterminandName'].value_counts(sort=True).head(10)
wwtp_counts = df['TreatmentPlant'].value_counts(sort=True).head(10)

# Metrics
c1, c2, c3 = st.columns(3)
c1.metric('Number of samples',
          f'{n_samples:,}',
          delta=f'{n_samples_raw:,} before parsing',
          delta_arrow='off',
          border=True)
c2.metric('Number of determinands', n_determinands, border=True)
c3.metric('Number of WWTPs', n_wwtps, border=True)

# Resample by month
samples_over_time = (
    df.with_columns(
        pl.col('SampleDateTime').dt.strftime('%Y-%m').alias('YearMonth')
    )
    .group_by('YearMonth')
    .agg(pl.len().alias('count'))
    .sort('YearMonth')
)

st.bar_chart(samples_over_time, x='YearMonth', y='count',
             x_label='', y_label='Number of samples')

st.write('### Most sampled determinands')
st.bar_chart(determinand_counts, x='NameDeterminandName', y='count',
             x_label='', y_label='', sort=False)

st.write('### Most sampled WWTPs')
st.bar_chart(wwtp_counts, x='TreatmentPlant', y='count',
             x_label='', y_label='', sort=False)


st.divider()

# Choose determinands
all_determinands = df['NameDeterminandName'].unique().sort().to_list()
determinands = st.multiselect('Select determinands', options=all_determinands)

# Filter the dataset for the selected determinands
df_determinands = df.filter(pl.col('NameDeterminandName').is_in(determinands))

# Let the user download a CSV for these determinands
st.download_button(
    label='Download CSV',
    data=df_determinands.write_csv().encode('utf-8-sig'),
    file_name='data.csv',
    mime='text/csv'
)

# Metrics for these determinands
n_samples_determinands = len(df_determinands)
n_wwtps_determinands = df_determinands['TreatmentPlant'].n_unique()
c1, c2 = st.columns(2)
c1.metric('Number of samples', f'{n_samples_determinands:,}', border=True)
c2.metric('Number of WWTPs', n_wwtps_determinands, border=True)


# Samples per location
samples_per_location = df_determinands['SampleLocationName'].value_counts()
st.write('### Samples per location')
st.bar_chart(samples_per_location, x='SampleLocationName', y='count',
             y_label='', x_label='', sort=False)

# Average concentration per location
# First filter out "Spread to Land" as we can't convert the units
df_determinands_aq = df_determinands.filter(
    ~pl.col('SampleLocationName').is_in(['Spread To land', 'On STW Site'])
)
# Get the units
units = df_determinands_aq['UnitsName'].unique().to_list()
valid_units = {'µg/l', 'mg/l', 'ng/l'}
unrecognised = set(units) - valid_units
# If we can deal with the conversion, go ahead
if (not unrecognised) or (determinands == ['pH']):
    if not unrecognised:
        conversion = {'ng/l': 0.001, 'µg/l': 1.0, 'mg/l': 1000.0}
        df_determinands_aq = df_determinands_aq.with_columns(
            (pl.col('SampleValue') * pl.col('UnitsName')
             .replace(conversion)
             .cast(pl.Float64))
            .alias('SampleValue')
        )
        units = 'µg/l'
    else:
        units = ''
    # Get the geomean per location
    geomean_per_location = (
        df_determinands_aq
        .group_by('SampleLocationName')
        .agg(pl.col('SampleValue')
             .log().mean().exp().alias('AverageConcentration'))
    )
    # Plot the graph
    st.write('### Concentrations per location')
    st.write('Excluding "Spread To land" and "On STW Site" due to inconsistent units.')
    fig = px.box(
        df_determinands_aq.to_pandas(),
        x='SampleLocationName',
        y='SampleValue',
        labels={'SampleValue': 'pH' if determinands == ['pH']
                else f'Concentration ({units})',
                'SampleLocationName': ''},
        points='outliers',
        log_y=False if determinands == ['pH'] else True
    )
    fig.add_trace(go.Scatter(
        x=geomean_per_location['SampleLocationName'].to_list(),
        y=geomean_per_location['AverageConcentration'].to_list(),
        mode='markers',
        marker=dict(symbol='diamond', size=10, color='red'),
        name='Geometric mean'
    ))
    fig.update_layout(
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    st.plotly_chart(fig, width='stretch')
else:
    st.warning(f'Cannot convert units for '
               f'{"these determinands" if len(determinands) > 1
                  else "this determinand"}. '
               f'Units: {units}.')
