import pandas as pd
import plotly.graph_objects as go


pd.set_option('future.no_silent_downcasting', True)

def _code_mapping(df, src, targ):
    '''map labels in src and targ columns to integers'''
    df[targ] = df[targ].astype(str)

    labels = sorted(list(set(list(df[src]) + list(df[targ]))))

    # create a label code mapping
    codes = range(len(labels))
    lc_map = dict(zip(labels, codes))

    df = df.replace({src: lc_map, targ: lc_map})
    return df, labels

def make_sankey(df, src, targ, vals=None, **kwargs):
    '''
    create a sankey figure
    df - dataframe
    src - source node column
    targ - target node column
    vals - link values
    '''
    if vals:
        values = df[vals]
    else:
        values = [1] * len(df)
    df, labels = _code_mapping(df, src, targ)
    link = {'source': df[src], 'target': df[targ], 'value': values}

    thickness = kwargs.get('thickness', 50)
    pad = kwargs.get('pad', 50)

    node = {'label': labels, 'thickness': thickness, 'pad': pad}

    sk = go.Sankey(node = node, link=link)
    fig = go.Figure(sk)
    fig.show()

    return fig

def make_sankey2(df, src, targ, cols, vals=None, **kwargs):
    '''
    Create a multi-layered Sankey diagram.
    df - dataframe
    src - source node column
    targ - target node column
    cols - list of columns to create layers (e.g., 'Nationality', 'Gender', 'Decade')
    vals - link values
    kwargs - keyword arguments
    '''

    #initializing pairs list to collect all new source-target pairs that will be appended to new data frame
    pairs = []

    #Check if vals exists and setting them to values
    if vals:
        values = df[vals]
    else:
        values = [1] * len(df)


    #Looping through columns in cols to create source-target pairs
    for i in range(len(cols) - 1):
        src_col = cols[i]
        targ_col = cols[i + 1]
        #Creating new df that includes new source-target
        if vals:
            if vals in df.columns:
                pair_df = df[[src_col, targ_col, vals]].rename(columns={src_col: 'src', targ_col: 'targ'})
            else:
                continue
        else:
            pair_df = df[[src_col, targ_col]].rename(columns={src_col: 'src', targ_col: 'targ'})
            pair_df['Values'] = values
        #Append to pairs
        pairs.append(pair_df)

    #Concatenating new pairs into a single DataFrame
    stacked_df = pd.concat(pairs, ignore_index=True)

    #Re-aggregating vals by source-target combinations after stacking columns
    final_df = stacked_df.groupby(['src', 'targ'], as_index=False).sum()

    final_df, labels = _code_mapping(final_df, 'src', 'targ')

    link = {'source': final_df['src'], 'target': final_df['targ'], 'value': final_df['Values']}

    thickness = kwargs.get('thickness', 50)
    pad = kwargs.get('pad', 50)
    node = {'label': labels, 'thickness': thickness, 'pad': pad}
    sk = go.Sankey(node=node, link=link)

    fig = go.Figure(sk)
    fig.show()

    return fig
