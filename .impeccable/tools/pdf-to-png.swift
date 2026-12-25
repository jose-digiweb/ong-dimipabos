import PDFKit
import AppKit
let d=PDFDocument(url:URL(fileURLWithPath:CommandLine.arguments[1]))!; print("pages",d.pageCount)
for i in 0..<d.pageCount{ let p=d.page(at:i)!; let im=p.thumbnail(of:NSSize(width:1080,height:1350),for:.mediaBox); let r=NSBitmapImageRep(data:im.tiffRepresentation!)!; try! r.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:CommandLine.arguments[2]+"-\(i).png")) }
