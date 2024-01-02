import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import csv as csv
import pandas as pd

@anvil.server.callable
def pull_data():

  return app_tables.some_data.get(name='beatles')['data_file']
  
  
@anvil.server.callable
def add_table(media):

    app_tables.some_data.add_row(name="jss", data_file=media)
    # my_bytes=media.get_bytes()
    # my_string = str(my_bytes, 'utf-8')
    # df = pd.read_csv(pd.compat.StringIO(my_string))
    # df = df.replace({pd.np.nan: None})
    
    # for d in df.to_dict(orient="records"):
    #  app_tables.beatles.add_row(**d)

