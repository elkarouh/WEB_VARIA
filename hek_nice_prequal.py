#!/usr/bin/env python3
from __future__ import annotations
from nicegui import ui
import pandas as pd
from random import random
from dataclasses import dataclass, field, fields
import dataclasses
from pathlib import Path
from types import MethodType
from rich import print

@dataclass
class ChartData:
    x: list[str]
    y: list[int]

@dataclass
class Chart:
    name: str
    type: str
    stack: str
    data: ChartData
    markArea: dict[str,str]= field(default_factory=dict)

@dataclass
class Prediction:
  ifps_id: str
  arcid: str
  covg: str
  timestamp_date: str
  timestamp_time: str
  model: str
  reason: str
  prediction: str
  lat_diff_avg: str
  lat_diff_max: str
  level_diff_avg: str
  level_diff_max : str
  time_diff_avg: str
  time_diff_max: str
  adj_time_diff_avg: str
  adj_time_diff_max: str
  es: str
  lat_diff_davg: str
  lat_diff_dmax: str
  level_diff_davg: str
  level_diff_dmax: str
  time_diff_davg: str
  time_diff_dmax: str
  adj_time_diff_davg: str
  adj_time_diff_dmax: str
  des: str
  def __str__(self):
    field_str = ", ".join(f"{field.name}={getattr(self, field.name)}" for field in dataclasses.fields(self))
    return f"{self.__class__.__name__}({field_str})"
  @classmethod
  def construct_from_line(cls, line: str) -> Prediction | None:
    NUMBER_FIELDS=len(fields(cls))
    if len(line.split())!=NUMBER_FIELDS:
        #print ("ACTUAL NUMBER OF FIELDS=",len(line.split()))
        #print ("LINE IS INCOMPLETE, PLEASE FIX THE FILE",len(line))
        #print ("LINE=",line)
        return None
    parts=line.split()
    attr_dict= {field.name:val for field,val in zip(fields(cls),parts)}
    return Prediction(**attr_dict) # Prediction is a dataclass
##########################################################################
cachedir = '/tmp/cache'
from joblib import Memory
memory = Memory(cachedir, verbose=0)
#@memory.cache
def compute_predictions(input_filename):
    predictions=[]
    with open(input_filename) as f:
        for line in f:
            if not (myPrediction:=Prediction.construct_from_line(line)):
                continue
            #print(myPrediction)
            predictions.append(myPrediction)
    all_preds=pd.DataFrame(predictions)
    all_preds['arcid']=all_preds['arcid']+"--"+all_preds['ifps_id']
    list_of_arcids=all_preds['arcid'].unique()
    return all_preds, list_of_arcids
#raise SystemExit
############################################################################
def select_charts(all_preds):
    # filter on arcid
    preds=all_preds[all_preds['arcid'] == G.current_arcid]
    x_labels=(preds['timestamp_time']+"\n"+preds['reason']+"\n"+preds['prediction']).tolist()
    print(f"{len(x_labels)=} {G.current_arcid=}")
    # filter on dimension
    match G.current_dimension:
        case "LATERAL DIMENSION":
            lat_diff_max=preds['lat_diff_max']
            lat_diff_avg=preds['lat_diff_avg']
            chart1=Chart(name="LAT_DIFF_MAX", type='line', stack='', data=lat_diff_max.tolist())
            chart2=Chart(name="LAT_DIFF_AVG", type='line', stack='', data=lat_diff_avg.tolist())
            units='NM'
        case "LEVEL DIMENSION":
            level_diff_max=preds['level_diff_max']
            level_diff_avg=preds['level_diff_avg']
            chart1=Chart(name="LEVEL_DIFF_MAX", type='line', stack='', data=level_diff_max.tolist())
            chart2=Chart(name="LEVEL_DIFF_AVG", type='line', stack='', data=level_diff_avg.tolist())
            units='FL'
        case "TIME DIMENSION":
            time_diff_avg=preds['time_diff_avg']
            time_diff_max=preds['time_diff_max']
            units='SEC'
            chart1=Chart(name="TIME_DIFF_MAX", type='line', stack='', data=time_diff_max.tolist())
            chart2=Chart(name="TIME_DIFF_AVG", type='line', stack='', data=time_diff_avg.tolist(),
              markArea=dict(
                itemStyle=dict(color= 'rgba(255, 173, 177, 0.4)'),
                data=[
                  [
                    dict(name= 'Morning Peak', xAxis= '10:01'),
                    dict(xAxis='10:02')
                  ],
                  [
                    dict(name= 'Evening Peak', xAxis= '10:05'),
                    dict(xAxis='10:06')
                  ],
                ]
              )
            )
    return  [chart1, chart2], x_labels, units
def compute_options(all_preds):
    charts, x_labels, units=select_charts(all_preds)
    return dict(
      title=dict(text='PREQUAL RESULTS', subtext=G.current_arcid),
      xAxis=dict(type='category', boundaryGap=False,data=x_labels, axisTick=dict(alignWithLabel=True), axisLabel=dict(rotate=60)),
      legend=dict(data=[ch.name for ch in charts]),
      #dataset=my_dataset,
      #series=[dict(type='line'),dict(type='line'),dict(type='line'),dict(type='line'),dict(type='line')],
      series=charts,
      tooltip=dict(trigger='axis'),
      toolbox=dict(show=True,
                  feature=dict(magicType=dict(show=True, type=['stack', 'tiled']),
                               saveAsImage=dict(show=True))
                  ),
      grid=dict(left='3%',right='4%',bottom='3%',containLabel=True),
      yAxis=dict(type='value', axisLabel=dict(formatter='{value} '+units), axisPointer=dict(snap=True)),
      dataZoom=[ #dict(type='inside', start=0, end=100),
                 #dict(start=0,end=10),
                 #dict(type='slider', xAxisIndex=0, minSpan=5, bottom=0),
          ],
    )

########################### MAIN ###############################################
dir_path = Path("ARCID")
import sys
if sys.argv[1:]:
    input_filename=sys.argv[1]
else:
    input_filename=Path.home() / ".local" / "WEB" / "prequal_results_20230717.extract.txt"
all_preds, list_of_arcids=compute_predictions(input_filename)
print("DONE computing predictions")
class G:
    current_arcid=list_of_arcids[0]
    current_dimension='LATERAL DIMENSION'

prequal_chart_options = compute_options(all_preds)
my_chart = ui.echart(prequal_chart_options)
dimension_choices=["LATERAL DIMENSION","LEVEL DIMENSION","TIME DIMENSION"]
def on_change_dimension(e):
    print("you chose", e.value)
    G.current_dimension=e.value
    new_options=compute_options(all_preds)
    my_chart.options['title'] = new_options['title']
    my_chart.options['xAxis'] = new_options['xAxis']
    my_chart.options['yAxis'] = new_options['yAxis']
    my_chart.options['series'] = new_options['series']
    my_chart.options['legend'] = new_options['legend']
    my_chart.update()
ui.select(options=dimension_choices, with_input=True, value=G.current_dimension,on_change=on_change_dimension)
def on_change_arcid(e):
    print("you chose", e.value)
    G.current_arcid=e.value
    new_options=compute_options(all_preds)
    my_chart.options['title'] = new_options['title']
    my_chart.options['xAxis'] = new_options['xAxis']
    my_chart.options['yAxis'] = new_options['yAxis']
    my_chart.options['series'] = new_options['series']
    my_chart.options['legend'] = new_options['legend']
    my_chart.update()
ui.select(options=list_of_arcids.tolist(), with_input=True, value=G.current_arcid,on_change=on_change_arcid)

ui.run(port=8081)

#def update():
#    echart.options['series'][0]['data'][0] = random()
#    echart.update()
#ui.button('Update', on_click=update)
