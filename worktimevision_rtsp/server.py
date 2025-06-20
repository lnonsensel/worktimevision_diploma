import gi
import cv2

import numpy as np
from dataclasses import dataclass

import os
gi.require_version('Gst', '1.0')
gi.require_version('GstRtspServer', '1.0')
from gi.repository import Gst, GstRtspServer, GObject

@dataclass
class ServerOptions:
    device_id: str | int
    fps: int
    image_width: int
    image_height: int
    port: int
    stream_uri: str

def run_server(opt: ServerOptions):
    class SensorFactory(GstRtspServer.RTSPMediaFactory):
        def __init__(self, **properties):
            super(SensorFactory, self).__init__(**properties)
            self.cap = cv2.VideoCapture(opt.device_id)
            self.number_frames = 0
            self.fps = opt.fps
            self.duration = 1 / self.fps * Gst.SECOND
            self.launch_string = 'appsrc name=source is-live=true block=true format=GST_FORMAT_TIME ' \
                                'caps=video/x-raw,format=BGR,width={},height={},framerate={}/1 ' \
                                '! videoconvert ! video/x-raw,format=I420 ' \
                                '! x264enc speed-preset=ultrafast tune=zerolatency ' \
                                '! rtph264pay config-interval=1 name=pay0 pt=96' \
                                .format(opt.image_width, opt.image_height, self.fps)

        def on_need_data(self, src, length):
            if self.cap.isOpened():
                ret, frame = self.cap.read()
                if ret:
                    frame = cv2.resize(frame, (opt.image_width, opt.image_height), \
                        interpolation = cv2.INTER_LINEAR)
                    # cv2.putText(frame, f"Frame nO {self.number_frames}", (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0,0,255), 3)
                    data = frame.tobytes()
                    buf = Gst.Buffer.new_allocate(None, len(data), None)
                    buf.fill(0, data)
                    buf.duration = self.duration
                    timestamp = self.number_frames * self.duration
                    buf.pts = buf.dts = int(timestamp)
                    buf.offset = timestamp
                    self.number_frames += 1
                    retval = src.emit('push-buffer', buf)
                    # print('pushed buffer, frame {}, duration {} ns, durations {} s'.format(self.number_frames,
                    #                                                                     self.duration,
                    #                                                                     self.duration / Gst.SECOND))
                    # if retval != Gst.FlowReturn.OK:
                    #     print(retval)

        def do_create_element(self, url):
            return Gst.parse_launch(self.launch_string)
        
        def do_configure(self, rtsp_media):
            self.number_frames = 0
            appsrc = rtsp_media.get_element().get_child_by_name('source')
            appsrc.connect('need-data', self.on_need_data)

    class GstServer(GstRtspServer.RTSPServer):
        def __init__(self, **properties):
            super(GstServer, self).__init__(**properties)
            self.factory = SensorFactory()
            self.factory.set_shared(True)
            self.set_service(str(opt.port))
            self.get_mount_points().add_factory(opt.stream_uri, self.factory)
            self.attach(None)

    GObject.threads_init()
    Gst.init(None)
    server = GstServer()
    loop = GObject.MainLoop()
    loop.run()

if __name__ == '__main__':
    if '.env' in os.listdir('.'):
        from dotenv import load_dotenv
        load_dotenv('./.env')
    device_id = os.getenv('DEVICE_ID')
    fps = int(os.getenv('FPS'))
    image_width = int(os.getenv('IMAGE_WIDTH'))
    image_height = int(os.getenv('IMAGE_HEIGHT'))
    port = int(os.getenv('PORT'))
    stream_uri = os.getenv('STREAM_URI')

    options = ServerOptions(
        device_id=device_id,
        fps=fps,
        image_width=image_width,
        image_height=image_height,
        port=port,
        stream_uri=stream_uri
    )
    run_server(options)