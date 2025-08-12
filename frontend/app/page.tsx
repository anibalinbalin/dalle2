'use client'

import { useState, useEffect } from 'react'
import PromptInput from '@/components/prompt-input'
import ImageGrid from '@/components/image-grid'
import GenerationStatus from '@/components/generation-status'
import HistorySidebar from '@/components/history-sidebar'
import ApiKeyModal from '@/components/api-key-modal'

export default function Home() {
  const [images, setImages] = useState<any[]>([])
  const [isGenerating, setIsGenerating] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [currentPrompt, setCurrentPrompt] = useState('')
  const [enhancedPrompt, setEnhancedPrompt] = useState<string | null>(null)
  const [showHistory, setShowHistory] = useState(false)
  const [showApiKeyModal, setShowApiKeyModal] = useState(false)
  const [apiKey, setApiKey] = useState('')

  // Load API key from localStorage on mount
  useEffect(() => {
    const storedKey = localStorage.getItem('openai_api_key')
    if (storedKey) {
      setApiKey(storedKey)
    } else {
      // Show modal if no key is stored
      setShowApiKeyModal(true)
    }
  }, [])

  const handleSaveApiKey = (key: string) => {
    if (key) {
      localStorage.setItem('openai_api_key', key)
      setApiKey(key)
    } else {
      localStorage.removeItem('openai_api_key')
      setApiKey('')
    }
  }

  const handleGenerate = async (
    prompt: string,
    options: {
      size: string
      count: number
    }
  ) => {
    if (!apiKey) {
      setError('Please add your OpenAI API key')
      setShowApiKeyModal(true)
      return
    }

    setIsGenerating(true)
    setError(null)
    setCurrentPrompt(prompt)
    setEnhancedPrompt(null)
    
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiUrl}/api/generate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': apiKey,
        },
        body: JSON.stringify({
          prompt,
          size: options.size,
          n: options.count,
        }),
      })

      if (!response.ok) {
        if (response.status === 401) {
          throw new Error('Invalid API key. Please check your OpenAI API key.')
        }
        throw new Error(`Generation failed: ${response.statusText}`)
      }

      const data = await response.json()
      
      if (data.error) {
        throw new Error(data.error)
      }

      setImages(data.images)
      setEnhancedPrompt(data.enhanced_prompt)
    } catch (err) {
      if (err instanceof TypeError && err.message.includes('Failed to fetch')) {
        setError('Unable to connect to backend. Please ensure the backend server is running on port 8000.')
      } else {
        setError(err instanceof Error ? err.message : 'Generation failed')
      }
      setImages([])
    } finally {
      setIsGenerating(false)
    }
  }

  return (
    <div className="min-h-screen bg-white dark:bg-black">
      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-800 bg-white dark:bg-black sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 bg-black dark:bg-white rounded flex items-center justify-center">
                <span className="text-white dark:text-black font-bold text-sm">D2</span>
              </div>
              <h1 className="text-lg font-semibold text-black dark:text-white">
                DALL·E 2
              </h1>
            </div>
            <div className="flex items-center gap-2">
              <button
                onClick={() => setShowApiKeyModal(true)}
                className={`px-3 py-1.5 text-sm font-medium border rounded-md transition-colors ${
                  apiKey 
                    ? 'border-gray-200 dark:border-gray-800 text-black dark:text-white hover:bg-gray-50 dark:hover:bg-gray-900' 
                    : 'border-red-200 dark:border-red-800 text-red-600 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-900/20'
                }`}
              >
                {apiKey ? 'API Key' : 'Add API Key'}
              </button>
              <button
                onClick={() => setShowHistory(!showHistory)}
                className="px-3 py-1.5 text-sm font-medium text-black dark:text-white border border-gray-200 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-900 rounded-md transition-colors"
              >
                {showHistory ? 'Hide' : 'Show'} History
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="flex">
        {/* Main Content */}
        <main className={`flex-1 transition-all duration-300 ${showHistory ? 'mr-80' : ''}`}>
          <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            {/* Prompt Input Section */}
            <div className="mb-8">
              <PromptInput onGenerate={handleGenerate} isGenerating={isGenerating} />
            </div>

            {/* Status Display */}
            {(isGenerating || error || enhancedPrompt) && (
              <div className="mb-8">
                <GenerationStatus
                  isGenerating={isGenerating}
                  error={error}
                  prompt={currentPrompt}
                  enhancedPrompt={enhancedPrompt}
                />
              </div>
            )}

            {/* Image Grid */}
            {images.length > 0 && (
              <div className="animate-in fade-in duration-500">
                <ImageGrid images={images} />
              </div>
            )}

            {/* Empty State */}
            {!isGenerating && images.length === 0 && !error && (
              <div className="text-center py-16">
                <div className="w-20 h-20 mx-auto mb-6 bg-gray-50 dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-lg flex items-center justify-center">
                  <svg
                    className="w-10 h-10 text-gray-400"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={1.5}
                      d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"
                    />
                  </svg>
                </div>
                <h2 className="text-lg font-semibold text-black dark:text-white mb-2">
                  Ready to create
                </h2>
                <p className="text-sm text-gray-600 dark:text-gray-400">
                  Enter a prompt to generate images
                </p>
              </div>
            )}
          </div>
        </main>

        {/* History Sidebar */}
        {showHistory && (
          <HistorySidebar
            onClose={() => setShowHistory(false)}
            onSelectGeneration={(generation) => {
              setImages(generation.images)
              setCurrentPrompt(generation.prompt)
              setEnhancedPrompt(generation.enhanced_prompt)
            }}
          />
        )}
      </div>

      {/* API Key Modal */}
      <ApiKeyModal
        isOpen={showApiKeyModal}
        onClose={() => setShowApiKeyModal(false)}
        onSave={handleSaveApiKey}
        currentKey={apiKey}
      />
    </div>
  )
}
