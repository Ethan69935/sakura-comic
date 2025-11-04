const NodeMediaServer = require('node-media-server');
const axios = require('axios');

const config = {
  rtmp: {
    port: 1935,
    chunk_size: 60000,
    gop_cache: true,
    ping: 30,
    ping_timeout: 60
  },
  http: {
    port: 8000,
    mediaroot: './media',
    allow_origin: '*'
  },
  trans: {
    // use local ffmpeg executable if present in this folder (./ffmpeg.exe)
    // put ffmpeg.exe into this nms folder and NMS will use it
    ffmpeg: './ffmpeg.exe', // or absolute path 'C:\\ffmpeg\\bin\\ffmpeg.exe'
    tasks: [
      {
        app: 'live',
        hls: true,
        hlsFlags: '[hls_time=2:hls_list_size=3:hls_flags=delete_segments]',
        mp4: false
      }
    ]
  }
};

const nms = new NodeMediaServer(config);

nms.on('prePublish', async (id, StreamPath, args) => {
  const parts = StreamPath.split('/');
  const streamKey = parts[2] || '';
  console.log('[prePublish]', id, StreamPath, args);
  try {
    const resp = await axios.post('http://127.0.0.1:5000/stream/on_publish', null, { params: { name: streamKey } });
    console.log('on_publish status', resp.status);
  } catch (err) {
    console.error('on_publish failed', err.message || err);
    const session = nms.getSession(id);
    if (session) session.reject();
  }
});

nms.on('prePlay', (id, StreamPath, args) => {
  console.log('[prePlay]', id, StreamPath, args);
});

nms.run();
console.log('Node-Media-Server running (RTMP:1935, HTTP:8000)');
