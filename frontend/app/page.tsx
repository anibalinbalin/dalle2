'use client'

import { useState } from 'react'
import PromptInput from '@/components/prompt-input'
import ImageGrid from '@/components/image-grid'
import GenerationStatus from '@/components/generation-status'
import HistorySidebar from '@/components/history-sidebar'

export default function Home() {
  const [images, setImages] = useState<any[]>([])
  const [isGenerating, setIsGenerating] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [currentPrompt, setCurrentPrompt] = useState('')
  const [enhancedPrompt, setEnhancedPrompt] = useState<string | null>(null)
  const [showHistory, setShowHistory] = useState(false)

  const handleGenerate = async (
    prompt: string,
    options: {
      size: string
      enhance: boolean
      rawMode: boolean
      count: number
    }
  ) => {
    setIsGenerating(true)
    setError(null)
    setCurrentPrompt(prompt)
    setEnhancedPrompt(null)
    
    try {
      const response = await fetch('http://localhost:8000/api/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          prompt,
          size: options.size,
          enhance_prompt: options.enhance,
          raw_mode: options.rawMode,
          n: options.count,
        }),
      })

      if (!response.ok) {
        throw new Error(`Generation failed: ${response.statusText}`)
      }

      const data = await response.json()
      
      if (data.error) {
        throw new Error(data.error)
      }

      setImages(data.images)
      setEnhancedPrompt(data.enhanced_prompt)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Generation failed')
      setImages([])
    } finally {
      setIsGenerating(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 dark:from-gray-900 dark:to-gray-800">
      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-700 bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-purple-500 to-pink-500 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-xl">D2</span>
              </div>
              <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                DALL·E 2 Generator
              </h1>
            </div>
            <button
              onClick={() => setShowHistory(!showHistory)}
              className="px-4 py-2 text-sm font-medium text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 rounded-lg transition-colors"
            >
              {showHistory ? 'Hide' : 'Show'} History
            </button>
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
                <div className="w-24 h-24 mx-auto mb-6 bg-gray-100 dark:bg-gray-800 rounded-full flex items-center justify-center">
                  <svg
                    className="w-12 h-12 text-gray-400"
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
                <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                  Ready to create
                </h2>
                <p className="text-gray-600 dark:text-gray-400">
                  Enter a prompt above to generate images with DALL·E 2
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
    </div>
  )
}
