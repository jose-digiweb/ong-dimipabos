// Writes one vector PDF per SVG version. Usage: swift pdf.swift layers.json <folder>
import Foundation
import CoreGraphics
let J=try! JSONSerialization.jsonObject(with:Data(contentsOf:URL(fileURLWithPath:CommandLine.arguments[1]))) as! [String:[[Any]]]
func rgb(_ h:String)->CGColor{ let v=Int(h.dropFirst(),radix:16)!; return CGColor(colorSpace:CGColorSpace(name:CGColorSpace.sRGB)!,components:[CGFloat(v>>16&255)/255,CGFloat(v>>8&255)/255,CGFloat(v&255)/255,1])! }
for (n,L) in J { var b=CGRect(x:0,y:0,width:600,height:600); let c=CGContext(URL(fileURLWithPath:"\(CommandLine.arguments[2])/\(n).pdf") as CFURL,mediaBox:&b,nil)!
  c.beginPDFPage(nil); c.translateBy(x:0,y:600); c.scaleBy(x:0.5,y:-0.5)
  for l in L { let p=CGMutablePath(); for e in l[2] as! [[Any]] { let v=(e[1] as! [Any]).map{CGFloat(($0 as! NSNumber).doubleValue)}
      switch e[0] as! String { case "M":p.move(to:CGPoint(x:v[0],y:v[1])); case "L":p.addLine(to:CGPoint(x:v[0],y:v[1])); case "C":p.addCurve(to:CGPoint(x:v[4],y:v[5]),control1:CGPoint(x:v[0],y:v[1]),control2:CGPoint(x:v[2],y:v[3])); default:p.closeSubpath() } }
    c.addPath(p); c.setFillColor(rgb(l[0] as! String)); c.fillPath(using:(l[1] as! String)=="evenodd" ? .evenOdd : .winding) }
  c.endPDFPage(); c.closePDF() }
