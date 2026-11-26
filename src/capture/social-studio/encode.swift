// Encodes a folder of JPEG/PNG frames into an H.264 MP4 at a constant frame rate.
// frames.txt lists "<file> <seconds>" (screencast timestamps); each output frame shows the latest source frame
// at or before its time, so pauses in the screencast hold the last image.
// usage: swift encode.swift <framesDir> <out.mp4> <width> <height> <fps> <bitsPerSecond>
import AVFoundation
import CoreGraphics
import CoreVideo
import Foundation
import ImageIO

let a = CommandLine.arguments
let dir = URL(fileURLWithPath: a[1])
let out = URL(fileURLWithPath: a[2])
let W = Int(a[3])!, H = Int(a[4])!, fps = Int32(a[5])!, bps = Int(a[6])!
let list = try! String(contentsOf: dir.appendingPathComponent("frames.txt"), encoding: .utf8)
let frames: [(String, Double)] = list.split(separator: "\n").map { l in
  let p = l.split(separator: " "); return (String(p[0]), Double(p[1])!)
}
try? FileManager.default.removeItem(at: out)
let w = try! AVAssetWriter(outputURL: out, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
  AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: W, AVVideoHeightKey: H,
  AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: bps, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoMaxKeyFrameIntervalKey: Int(fps) * 2],
])
input.expectsMediaDataInRealTime = false
let ad = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
  kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32ARGB, kCVPixelBufferWidthKey as String: W, kCVPixelBufferHeightKey as String: H,
])
w.shouldOptimizeForNetworkUse = true
w.add(input)
w.startWriting()
w.startSession(atSourceTime: .zero)

func image(_ name: String) -> CGImage {
  let src = CGImageSourceCreateWithURL(dir.appendingPathComponent(name) as CFURL, nil)!
  return CGImageSourceCreateImageAtIndex(src, 0, nil)!
}
let t0 = frames[0].1, total = frames.last!.1 - t0 + 1.0
let count = Int(total * Double(fps))
var idx = 0
var cache: (Int, CGImage)? = nil
for n in 0..<count {
  let t = Double(n) / Double(fps)
  while idx + 1 < frames.count && frames[idx + 1].1 - t0 <= t { idx += 1 }
  let img: CGImage
  if let c = cache, c.0 == idx { img = c.1 } else { img = image(frames[idx].0); cache = (idx, img) }
  while !input.isReadyForMoreMediaData { usleep(2000) }
  var pb: CVPixelBuffer?
  CVPixelBufferPoolCreatePixelBuffer(nil, ad.pixelBufferPool!, &pb)
  CVPixelBufferLockBaseAddress(pb!, [])
  let ctx = CGContext(data: CVPixelBufferGetBaseAddress(pb!), width: W, height: H, bitsPerComponent: 8, bytesPerRow: CVPixelBufferGetBytesPerRow(pb!), space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipFirst.rawValue)!
  ctx.interpolationQuality = .high
  ctx.draw(img, in: CGRect(x: 0, y: 0, width: W, height: H))
  CVPixelBufferUnlockBaseAddress(pb!, [])
  ad.append(pb!, withPresentationTime: CMTime(value: CMTimeValue(n), timescale: fps))
}
input.markAsFinished()
let sem = DispatchSemaphore(value: 0)
w.finishWriting { sem.signal() }
sem.wait()
print("wrote \(out.path) \(count) frames, status \(w.status.rawValue)")
