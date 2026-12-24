import pandas as pd
import pytest
from report import read_data, summarize, export

@pytest.mark.parametrize("key,v",[
    ("gross",10200),("refund",2000),("net",8200),("unit_rate",2/9)])
def test_totals(key,v):
    assert summarize(*read_data())["Summary"].at[0,key] == pytest.approx(v)

@pytest.mark.parametrize("sheet,col,values",[
    ("Lines","sku",["001","002","003"]),("Lines","net",[1000,3200,4000]),
    ("Branches","rate",[.4,0]),("Products","sku",["003","002","001"]),
    ("Activity","net",[9200,-1000]),("Activity","month",["2026-01","2026-02"])])
def test_view(sheet,col,values):
    assert summarize(*read_data())[sheet][col].tolist()==values

@pytest.mark.parametrize("which,col,val",[
    (0,"line","L2"),(0,"qty","0"),(0,"cents",""),(0,"sku",None),
    (0,"branch","  "),(0,"date","2026-02-30"),(1,"event","R2"),
    (1,"units","3"),(1,"date","2026-01-01"),(1,"line","L9"),
    (1,"units","-1"),(0,"cents","3.1"),(1,"event",None)])
def test_invalid(which,col,val):
    pair=read_data()
    pair[which].at[0,col]=val
    with pytest.raises(ValueError):
        summarize(*pair)

def test_schema():
    s,r=read_data()
    with pytest.raises(ValueError):
        summarize(s.assign(currency="EUR"),r)

def test_invariance():
    s,r=read_data()
    a=summarize(s,r)
    b=summarize(s.iloc[::-1],pd.concat([r.iloc[::-1],r]))
    for k in a:
        pd.testing.assert_frame_equal(a[k],b[k])

def test_variant():
    s,r=read_data()
    r.at[1,"line"]="L3"
    t=summarize(s,r)
    assert t["Summary"].net[0]==8200 and t["Products"].sku[0]=="002"

def test_cutoff():
    s,r=read_data()
    r.at[1,"date"]="2026-02-01"
    assert summarize(s,r,"2026-02-01")["Summary"].net[0]==9200

def test_empty():
    s,r=read_data()
    assert summarize(s,r.iloc[:0])["Summary"].net[0]==10200

def test_join():
    s,r=read_data()
    j=s.assign(v=s.qty.astype(int)*s.cents.astype(int)).merge(r,on="line",how="left")
    assert len(j)==4 and j.v.sum()==13200

def test_roundtrip(tmp_path):
    tables=summarize(*read_data())
    export(tables,tmp_path)
    tabs=pd.read_excel(tmp_path/"report.xlsx",sheet_name=None,dtype={"sku":str})
    assert tabs["Exceptions"].empty and tabs["Summary"].net[0]==8200
    assert tabs["Lines"].sku.tolist()==["001","002","003"]
    assert pd.read_csv(tmp_path/"lines.csv",dtype={"sku":str}).sku[0]=="001"
    from PIL import Image
    with Image.open(tmp_path/"rates.png") as im:
        assert im.size==(1500,900)
        im.verify()
