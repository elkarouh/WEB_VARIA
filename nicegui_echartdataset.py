from nicegui import ui
from random import random
from dataclasses import dataclass, field
from pathlib import Path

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
##########################################################################
input_filename=Path.home() / "extract_BASELINE"
with open(input_filename) as f:
  for line in f:
    parts=line.split()
    if parts[25:] and parts[0]!='Ifps':
      #print(parts[5], len(parts))
      (Ifps_id, Arcid,Covg, Timestamp_date, Timestamp_hour,Model,Reason,Prediction, lat_diff_Avg, lat_diff_Max, level_diff_Avg, level_diff_Max, 
        time_diff_Avg, time_diff_Max, adj_time_diff_Avg, adj_time_diff_Max, 
        ES, 
        lat_diff_DAvg, lat_diff_DMax, level_diff_DAvg, level_diff_DMax, time_diff_DAvg, time_diff_DMax, adj_time_diff_DAvg, adj_time_diff_DMax, DES)=parts

##########################################################################
chart_title='Stacked Line'
x_labels=['10:01', '10:02', '10:03', '10:04', '10:05', '10:06', '10:07']
chart1_data=ChartData(x=x_labels, y=[120, 132, 101, 134, 90, 230, 210])
chart2_data=ChartData(x=x_labels, y=[220, 182, 191, 234, 290, 330, 310])
chart3_data=ChartData(x=x_labels, y=[150, 232, 201, 154, 190, 330, 410])
chart4_data=ChartData(x=x_labels, y=[320, 332, 201, 334, 390, 330, 320])
chart5_data=ChartData(x=x_labels, y=[820, 932, 901, 934, 1290, 1330, 1320])

chart1=Chart(name='Email', type='line', stack='', data=chart1_data.y)
chart2=Chart(name='Union Ads', type='line', stack='', data=chart2_data.y)
chart3=Chart(name='Video Ads', type='line', stack='', data=chart3_data.y)
chart4=Chart(name='Direct', type='line', stack='', data=chart4_data.y)
chart5=Chart(name='Search Engine', type='line', stack='', data=chart5_data.y,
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
charts= [ chart1, chart2, chart3, chart4, chart5]
charts_source=[[ch.name,*ch.data] for ch in charts]
#print(charts_source)
#raise SystemExit
stacked_line = dict(
  title=dict(text=chart_title, subtext="Hello"),
  xAxis=dict(type='category', boundaryGap=False,data=x_labels, axisTick=dict(alignWithLabel=True), axisLabel=dict(rotate=0)),
  legend=dict(data=[ch.name for ch in charts]),
  dataset=dict(source=charts_source),
  series=[dict(type='line')]*len(charts),
  tooltip=dict(trigger='axis'),
  toolbox=dict(show=True,
              feature=dict(magicType=dict(show=True, type=['stack', 'tiled']),
                           saveAsImage=dict(show=True))
              ),
  grid=dict(left='3%',right='4%',bottom='3%',containLabel=True),
  yAxis=dict(type='value', axisLabel=dict(formatter='{value} FL'), axisPointer=dict(snap=True)),   
)
from rich import print
#print(stacked_line)
#raise SystemExit
echart = ui.echart(stacked_line)

import pdir

choices=['Lateral diff', 'Level diff', 'Time diff', 'Adjusted time diff']
def on_change_cb(e):
    print(echart.options)
    print("you chose", e.value)
    #echart.options['series'][0].data[0] = random()
    echart.options['series'][0]['type'] = 'bar'
    echart.update()

choice=ui.select(options=choices, with_input=True, value='Lateral diff',on_change=on_change_cb)

ui.run()

#def update():
#    echart.options['series'][0]['data'][0] = random()
#    echart.update()
#ui.button('Update', on_click=update)

ui.run()

