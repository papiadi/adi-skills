import PDFKit; import AppKit
let a=CommandLine.arguments; let d=PDFDocument(url:URL(fileURLWithPath:a[1]))!
for i in 0..<d.pageCount { let p=d.page(at:i)!; let b=p.bounds(for:.mediaBox); let s:CGFloat=2
 let img=NSImage(size:NSSize(width:b.width*s,height:b.height*s)); img.lockFocus(); NSColor.white.set(); NSRect(x:0,y:0,width:b.width*s,height:b.height*s).fill()
 let c=NSGraphicsContext.current!.cgContext; c.scaleBy(x:s,y:s); p.draw(with:.mediaBox,to:c); img.unlockFocus()
 let r=NSBitmapImageRep(data:img.tiffRepresentation!)!; try! r.representation(using:.jpeg,properties:[:])!.write(to:URL(fileURLWithPath:"\(a[2])-\(i+1).jpg")) }
