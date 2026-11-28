import CoreGraphics
import Foundation
import ImageIO
import PDFKit
import UniformTypeIdentifiers

let rgb = CGColorSpace(name: CGColorSpace.sRGB)!
let gray = CGColorSpace(name: CGColorSpace.genericGrayGamma2_2)!

func raster(width: Int, height: Int, monochrome: Bool = false) -> CGContext {
    let layout: CGImageAlphaInfo = monochrome ? .none : .noneSkipLast
    let components = monochrome ? 1 : 4
    guard let context = CGContext(
        data: nil, width: width, height: height, bitsPerComponent: 8,
        bytesPerRow: width * components, space: monochrome ? gray : rgb,
        bitmapInfo: layout.rawValue
    ) else { fatalError("Cannot create raster") }
    context.setFillColor(gray: 1, alpha: 1)
    context.fill(CGRect(x: 0, y: 0, width: width, height: height))
    return context
}

func writePNG(_ image: CGImage, to url: URL) {
    guard let destination = CGImageDestinationCreateWithURL(
        url as CFURL, UTType.png.identifier as CFString, 1, nil
    ) else { fatalError("Cannot write \(url.lastPathComponent)") }
    CGImageDestinationAddImage(destination, image, nil)
    guard CGImageDestinationFinalize(destination) else { fatalError("Incomplete PNG") }
}

func readPNG(_ path: String) -> CGImage {
    let url = URL(fileURLWithPath: path)
    guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
        fatalError("Cannot read \(url.lastPathComponent)")
    }
    return image
}

func compare(_ first: String, _ second: String) -> Bool {
    let images = [readPNG(first), readPNG(second)]
    let width = images[0].width
    let height = images[0].height
    guard images[1].width == width && images[1].height == height else {
        print("Page dimensions differ")
        return false
    }
    let contexts = images.map { image -> CGContext in
        let context = raster(width: width, height: height)
        context.draw(image, in: CGRect(x: 0, y: 0, width: width, height: height))
        return context
    }
    let a = contexts[0].data!.assumingMemoryBound(to: UInt8.self)
    let b = contexts[1].data!.assumingMemoryBound(to: UInt8.self)
    var changed = 0
    for pixel in 0..<(width * height) {
        let offset = 4 * pixel
        if a[offset] != b[offset] || a[offset + 1] != b[offset + 1] ||
                a[offset + 2] != b[offset + 2] {
            changed += 1
        }
    }
    print("\(changed) changed pixels of \(width * height)")
    return changed == 0
}

let args = Array(CommandLine.arguments.dropFirst())
if args.count == 3 && args[0] == "--compare" {
    exit(compare(args[1], args[2]) ? 0 : 1)
}
guard args.count == 2 else { fatalError("Usage: render.swift PDF OUTPUT_DIRECTORY | --compare PNG PNG") }

let output = URL(fileURLWithPath: args[1], isDirectory: true)
try FileManager.default.createDirectory(at: output, withIntermediateDirectories: true)
guard let document = PDFDocument(url: URL(fileURLWithPath: args[0])), document.pageCount > 0 else {
    fatalError("Cannot open PDF")
}
for index in 0..<document.pageCount {
    guard let page = document.page(at: index) else { fatalError("Missing PDF page") }
    let box = page.bounds(for: .mediaBox)
    let width = 1500
    let scale = CGFloat(width) / box.width
    let height = Int((box.height * scale).rounded(.up))
    let pageName = "page-\(index + 1)"
    for monochrome in [false, true] {
        let context = raster(width: width, height: height, monochrome: monochrome)
        context.scaleBy(x: scale, y: scale)
        page.draw(with: .mediaBox, to: context)
        guard let image = context.makeImage() else { fatalError("Cannot render PDF page") }
        let suffix = monochrome ? "gray" : "color"
        writePNG(image, to: output.appendingPathComponent("\(pageName)-\(suffix).png"))
    }
    try (page.string ?? "").write(to: output.appendingPathComponent("\(pageName).txt"),
                                  atomically: true, encoding: .utf8)
    print("\(pageName) \(box.width) x \(box.height) pt, \(width) x \(height) px")
}
