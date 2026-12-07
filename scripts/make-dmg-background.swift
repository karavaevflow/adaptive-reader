import AppKit

let size = NSSize(width: 720, height: 480)
let image = NSImage(size: size)
image.lockFocus()
let bounds = NSRect(origin: .zero, size: size)
NSGradient(starting: NSColor(calibratedRed: 0.075, green: 0.092, blue: 0.125, alpha: 1),
           ending: NSColor(calibratedRed: 0.14, green: 0.18, blue: 0.23, alpha: 1))!
    .draw(in: bounds, angle: -22)

func text(_ value: String, at point: NSPoint, size: CGFloat, weight: NSFont.Weight, color: NSColor) {
    let style = NSMutableParagraphStyle()
    style.alignment = .center
    let attributes: [NSAttributedString.Key: Any] = [
        .font: NSFont.systemFont(ofSize: size, weight: weight),
        .foregroundColor: color,
        .paragraphStyle: style,
    ]
    NSAttributedString(string: value, attributes: attributes)
        .draw(in: NSRect(x: point.x, y: point.y, width: 720, height: size + 8))
}

let white = NSColor(calibratedWhite: 0.96, alpha: 1)
let muted = NSColor(calibratedRed: 0.68, green: 0.75, blue: 0.80, alpha: 1)
let mint = NSColor(calibratedRed: 0.39, green: 0.80, blue: 0.69, alpha: 1)
text("Adaptive Reader", at: NSPoint(x: 0, y: 397), size: 29, weight: .semibold, color: white)
text("Your reading workspace", at: NSPoint(x: 0, y: 365), size: 15, weight: .regular, color: muted)

let arrow = NSBezierPath()
arrow.lineWidth = 3
arrow.lineCapStyle = .round
arrow.move(to: NSPoint(x: 338, y: 228))
arrow.line(to: NSPoint(x: 384, y: 228))
mint.setStroke()
arrow.stroke()
let tip = NSBezierPath()
tip.move(to: NSPoint(x: 375, y: 238))
tip.line(to: NSPoint(x: 385, y: 228))
tip.line(to: NSPoint(x: 375, y: 218))
tip.lineWidth = 3
tip.lineCapStyle = .round
tip.lineJoinStyle = .round
tip.stroke()

text("Drag Adaptive Reader to Applications", at: NSPoint(x: 0, y: 64),
     size: 16, weight: .medium, color: white)
text("Then open it from Applications", at: NSPoint(x: 0, y: 40),
     size: 13, weight: .regular, color: muted)
image.unlockFocus()

let representation = NSBitmapImageRep(data: image.tiffRepresentation!)!
let png = representation.representation(using: .png, properties: [:])!
let target = CommandLine.arguments.dropFirst().first ?? "scripts/dmg-background.png"
try png.write(to: URL(fileURLWithPath: target))
