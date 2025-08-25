import { useEffect, useRef, useState } from 'react'
import './App.css'
import axios from 'axios'
import { Canvas } from '@react-three/fiber'
import { OrbitControls } from '@react-three/drei'

function PlaceholderHand() {
  return (
    <mesh>
      <boxGeometry args={[1, 0.2, 2]} />
      <meshStandardMaterial color="#34d399" />
    </mesh>
  )
}

function App() {
  const [backendUrl, setBackendUrl] = useState(import.meta.env.VITE_API_URL || 'http://localhost:8000')
  const [text, setText] = useState('hello')
  const [language, setLanguage] = useState('en')
  const [recognized, setRecognized] = useState('')
  const [signTokens, setSignTokens] = useState([])
  const [audioUrl, setAudioUrl] = useState('')
  const audioRef = useRef(null)
  const [videoFile, setVideoFile] = useState(null)
  const [audioFile, setAudioFile] = useState(null)

  const callTextToSign = async () => {
    const { data } = await axios.post(`${backendUrl}/api/text-to-sign`, { text, language })
    setSignTokens(data.tokens || [])
  }

  const callTextToSpeech = async () => {
    const resp = await axios.post(`${backendUrl}/api/text-to-speech`, { text, language }, { responseType: 'arraybuffer' })
    const blob = new Blob([resp.data], { type: 'audio/mpeg' })
    const url = URL.createObjectURL(blob)
    setAudioUrl(url)
  }

  const callHealth = async () => {
    await axios.get(`${backendUrl}/api/health`)
  }

  const uploadVideoSignToText = async () => {
    if (!videoFile) return
    const form = new FormData()
    form.append('file', videoFile)
    form.append('language', language)
    const { data } = await axios.post(`${backendUrl}/api/sign-to-text`, form, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    setRecognized(data.text || '')
  }

  const uploadAudioSpeechToText = async () => {
    if (!audioFile) return
    const form = new FormData()
    form.append('file', audioFile)
    form.append('language', language)
    const { data } = await axios.post(`${backendUrl}/api/speech-to-text`, form, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    setRecognized(data.text || '')
  }

  useEffect(() => {
    callHealth().catch(() => {})
  }, [])

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, padding: 16 }}>
      <div>
        <h2>Controls</h2>
        <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
          <input value={backendUrl} onChange={e => setBackendUrl(e.target.value)} style={{ width: '100%' }} placeholder="Backend URL" />
        </div>
        <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
          <input value={text} onChange={e => setText(e.target.value)} placeholder="Enter text" />
          <select value={language} onChange={e => setLanguage(e.target.value)}>
            <option value="en">English</option>
            <option value="sd">Sindhi</option>
          </select>
        </div>
        <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
          <button onClick={callTextToSign}>Text → Sign</button>
          <button onClick={callTextToSpeech}>Text → Speech</button>
          {audioUrl && (
            <button onClick={() => audioRef.current?.play()}>Play</button>
          )}
          <audio ref={audioRef} src={audioUrl} />
        </div>
        <div>
          <h3>Sign Tokens</h3>
          <pre style={{ background: '#111', color: '#eee', padding: 8 }}>{JSON.stringify(signTokens, null, 2)}</pre>
        </div>
      </div>
      <div style={{ height: 480, background: '#0b1220' }}>
        <Canvas camera={{ position: [2, 2, 4] }}>
          <ambientLight intensity={0.6} />
          <directionalLight position={[5, 5, 5]} intensity={1} />
          <PlaceholderHand />
          <OrbitControls />
        </Canvas>
        <div style={{ marginTop: 8, display: 'grid', gap: 8 }}>
          <div>
            <label>Video (sign → text): </label>
            <input type="file" accept="video/*" onChange={e => setVideoFile(e.target.files?.[0] || null)} />
            <button onClick={uploadVideoSignToText} disabled={!videoFile}>Upload</button>
          </div>
          <div>
            <label>Audio (speech → text): </label>
            <input type="file" accept="audio/*" onChange={e => setAudioFile(e.target.files?.[0] || null)} />
            <button onClick={uploadAudioSpeechToText} disabled={!audioFile}>Upload</button>
          </div>
          {recognized && (
            <div>
              <h3>Recognized Text</h3>
              <pre style={{ background: '#111', color: '#eee', padding: 8 }}>{recognized}</pre>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default App
