'use client'

interface GenerationStatusProps {
  isGenerating: boolean
  error: string | null
  prompt: string
  enhancedPrompt: string | null
}

export default function GenerationStatus({
  isGenerating,
  error,
  prompt,
  enhancedPrompt,
}: GenerationStatusProps) {
  if (isGenerating) {
    return (
      <div className="bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg p-4">
        <div className="flex items-center">
          <div className="flex-shrink-0">
            <svg className="animate-spin h-5 w-5 text-blue-600 dark:text-blue-400" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
          </div>
          <div className="ml-3">
            <h3 className="text-sm font-medium text-blue-800 dark:text-blue-300">
              Generating your image...
            </h3>
            <p className="mt-1 text-sm text-blue-700 dark:text-blue-400">
              This may take a few moments
            </p>
          </div>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-4">
        <div className="flex">
          <div className="flex-shrink-0">
            <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
              <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
            </svg>
          </div>
          <div className="ml-3">
            <h3 className="text-sm font-medium text-red-800 dark:text-red-300">
              Generation failed
            </h3>
            <p className="mt-1 text-sm text-red-700 dark:text-red-400">
              {error}
            </p>
          </div>
        </div>
      </div>
    )
  }

  if (enhancedPrompt && enhancedPrompt !== prompt) {
    return (
      <div className="bg-purple-50 dark:bg-purple-900/20 border border-purple-200 dark:border-purple-800 rounded-lg p-4">
        <div className="space-y-3">
          <div>
            <h4 className="text-sm font-medium text-purple-800 dark:text-purple-300 mb-1">
              Original Prompt:
            </h4>
            <p className="text-sm text-purple-700 dark:text-purple-400">
              {prompt}
            </p>
          </div>
          <div>
            <h4 className="text-sm font-medium text-purple-800 dark:text-purple-300 mb-1">
              Enhanced Prompt:
            </h4>
            <p className="text-sm text-purple-700 dark:text-purple-400">
              {enhancedPrompt}
            </p>
          </div>
        </div>
      </div>
    )
  }

  return null
}