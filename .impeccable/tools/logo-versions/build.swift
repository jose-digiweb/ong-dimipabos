// Works out the outlines of the dark and one-ink versions from shapes.json, into raw.json
import Foundation
import CoreGraphics
let J=try! JSONSerialization.jsonObject(with:Data(contentsOf:URL(fileURLWithPath:"shapes.json"))) as! [String:[String:Any]]
func path(_ a:Any)->CGPath{ let p=CGMutablePath(); for e in a as! [[Any]] { let c=e[0] as! String; let v=(e[1] as! [Any]).map{CGFloat(($0 as! NSNumber).doubleValue)}
  switch c { case "M":p.move(to:CGPoint(x:v[0],y:v[1])); case "L":p.addLine(to:CGPoint(x:v[0],y:v[1])); case "C":p.addCurve(to:CGPoint(x:v[4],y:v[5]),control1:CGPoint(x:v[0],y:v[1]),control2:CGPoint(x:v[2],y:v[3])); default:p.closeSubpath() } }
  return p }
let W=CGPathFillRule.winding, E=CGPathFillRule.evenOdd
extension CGPath {
  func or(_ b:CGPath)->CGPath{ isEmpty ? b : (b.isEmpty ? self : union(b,using:W)) }
  func minus(_ b:CGPath)->CGPath{ b.isEmpty ? self : subtracting(b,using:W) }
  func and(_ b:CGPath)->CGPath{ intersection(b,using:W) }
  func pen(_ w:CGFloat,_ cap:CGLineCap = .round)->CGPath{ copy(strokingWithWidth:w,lineCap:cap,lineJoin:.round,miterLimit:4).normalized(using:W) }
  func grow(_ r:CGFloat)->CGPath{ or(pen(2*r)) }
  func shrink(_ r:CGFloat)->CGPath{ minus(pen(2*r)) }
  func tr(_ t:CGAffineTransform)->CGPath{ var t=t; return copy(using:&t)! }
  var d2:String{ d(100) }
  var d:String{ d(10) }
  func d(_ q0:Double)->String{ var s=""; func f(_ p:CGPoint)->String{ func n(_ v:CGFloat)->String{ let r=(Double(v)*q0).rounded()/q0; return r==r.rounded() ? String(Int(r)) : String(r) }; return n(p.x)+" "+n(p.y) }
    applyWithBlock{ e in let q=e.pointee.points; switch e.pointee.type { case .moveToPoint:s+="M"+f(q[0]); case .addLineToPoint:s+="L"+f(q[0]); case .addQuadCurveToPoint:s+="Q"+f(q[0])+" "+f(q[1]); case .addCurveToPoint:s+="C"+f(q[0])+" "+f(q[1])+" "+f(q[2]); case .closeSubpath:s+="Z"; @unknown default:break } }
    return s } }
var raw:[String:[String:String]]=[:]
for (key,sm) in [("grande",false),("pequeno",true)] {
  let S=J[key]!
  func g(_ k:String)->CGPath{ path(S[k]!) }
  let bold=g("name").normalized(using:W).or(g("name").pen(3))   // the small version has slightly bolder letters
  let line=g("line").pen(sm ? 16 : 15)
  let brown=g("brown").normalized(using:E).or(g("lines").normalized(using:W)), heart=g("heart").normalized(using:W), brain=g("brain").normalized(using:W), hand=g("hand").normalized(using:W), s0=g("s0").normalized(using:W)
  // the light hand keeps its inner lines and loses the outline round it, so it is solid white up to its edge
  let R=CGMutablePath(); R.addLines(between:[(-40,770),(299,770),(304,800),(310,841),(310,862),(425,858),(488,803),(507,812),(507,1010),(-40,1010)].map{(p:(Double,Double))->CGPoint in CGPoint(x:p.0+(sm && p.0>290 && p.0<320 ? 3 : 0),y:p.1)}); R.closeSubpath()
  let band=s0.minus(s0.shrink(sm ? 16.5 : 9)).and(R)
  let slim:CGFloat = sm ? 2.6 : 1.6
  let face=brown.minus(band).shrink(slim).grow(slim).and(brown)
  let contour=face.grow(sm ? 14 : 10)
  let fil=CGMutablePath(); fil.addLines(between:(sm ? [(272,843),(297,806),(325,850)] : [(280,847),(298,815),(318,850)]).map{CGPoint(x:$0.0,y:$0.1)}); fil.closeSubpath()   // a clean inner corner where the neck meets the light hand
  let white=contour.or(s0).or(brain).or(hand).or(fil)
  // one ink: everything that is not white is a real hole; the heart is solid with a gap round it
  let gap=heart.grow(sm ? 20 : 15.5)
  let ink=white.minus(face).minus(gap).or(heart)
  let light=white.minus(face)   // white version with the red heart: the heart sits on it, inside its white outline
  raw[key]=["white":white.d2,"face":face.d2,"ink":ink.d2,"light":light.d2,"line":line.d2,"bold":bold.d2]
}
try! JSONSerialization.data(withJSONObject:raw).write(to:URL(fileURLWithPath:"raw.json"))
