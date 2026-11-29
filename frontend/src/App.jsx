import { useState } from 'react'
import { Languages, Copy, Check, Loader2, AlertCircle } from 'lucide-react'
import './App.css'

function App() {
  const [inputText, setInputText] = useState('')
  const [outputText, setOutputText] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [processingTime, setProcessingTime] = useState(null)
  const [copied, setCopied] = useState(false)

  const handleTranslate = async () => {
    if (!inputText.trim()) {
      setError('Введите текст для перевода')
      return
    }

    setLoading(true)
    setError('')
    setProcessingTime(null)

    try {
      const startTime = performance.now()

      const response = await fetch('/api/translate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: inputText }),
      })

      if (!response.ok) {
        throw new Error('Ошибка сервера')
      }

      const data = await response.json()
      setOutputText(data.translation)
      setProcessingTime(data.processing_time)
    } catch (err) {
      setError('Не удалось выполнить перевод. Убедитесь, что бэкенд запущен.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(outputText)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch (err) {
      console.error('Не удалось скопировать', err)
    }
  }

  const handleClear = () => {
    setInputText('')
    setOutputText('')
    setError('')
    setProcessingTime(null)
  }

  return (
      <div className="app">
        <div className="container">
          <header className="header">
            <div className="logo">
              <Languages size={32} />
              <h1>Synergy Translator</h1>
            </div>
            <p className="subtitle">
              Система автоматического перевода на основе нейросетей • RU → EN
            </p>
          </header>

          <div className="translator-grid">
            <div className="text-box">
              <label>
                <span>Исходный текст (RU)</span>
                <span className="char-count">{inputText.length} / 2000</span>
              </label>
              <textarea
                  value={inputText}
                  onChange={(e) => setInputText(e.target.value.slice(0, 2000))}
                  placeholder="Введите текст на русском языке..."
                  disabled={loading}
              />
            </div>

            <div className="text-box">
              <label>
                <span>Перевод (EN)</span>
                {outputText && (
                    <button className="copy-btn" onClick={handleCopy} title="Копировать">
                      {copied ? <Check size={16} /> : <Copy size={16} />}
                      {copied ? 'Скопировано' : 'Копировать'}
                    </button>
                )}
              </label>
              <textarea
                  value={outputText}
                  readOnly
                  placeholder="Здесь появится перевод..."
                  className="output"
              />
            </div>
          </div>

          {error && (
              <div className="error-message">
                <AlertCircle size={18} />
                <span>{error}</span>
              </div>
          )}

          {processingTime && (
              <div className="stats">
                <span>⏱ Время обработки: <strong>{processingTime} сек</strong></span>
              </div>
          )}

          <div className="controls">
            <button
                className="btn btn-translate"
                onClick={handleTranslate}
                disabled={loading || !inputText.trim()}
            >
              {loading ? (
                  <>
                    <Loader2 size={18} className="spin" />
                    Перевод...
                  </>
              ) : (
                  <>
                    <Languages size={18} />
                    Перевести
                  </>
              )}
            </button>

            <button
                className="btn btn-clear"
                onClick={handleClear}
                disabled={loading}
            >
              Очистить
            </button>
          </div>

          <footer className="footer">
            <p>Модель: Helsinki-NLP/opus-mt-ru-en • Архитектура: Seq2Seq Transformer</p>
            <p>Университет «Синергия» • Производственная практика 2026</p>
          </footer>
        </div>
      </div>
  )
}

export default App