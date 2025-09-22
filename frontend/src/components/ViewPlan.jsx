import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { ArrowLeft, Clock, Wrench, CheckCircle } from 'lucide-react'

function ViewPlan({ plan }) {
  const [displayPlan, setDisplayPlan] = useState(plan)
  const navigate = useNavigate()

  useEffect(() => {
    if (!plan) {
      navigate('/')
    }
  }, [plan, navigate])

  if (!displayPlan) {
    return (
      <div className="flex items-center justify-center min-h-64">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading plan...</p>
        </div>
      </div>
    )
  }

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString()
  }

  const formatProcessingTime = (seconds) => {
    if (seconds < 60) {
      return `${Math.round(seconds)}s`
    }
    return `${Math.round(seconds / 60)}m ${Math.round(seconds % 60)}s`
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="mb-6">
        <button
          onClick={() => navigate('/')}
          className="flex items-center text-primary-600 hover:text-primary-700 mb-4"
        >
          <ArrowLeft className="h-4 w-4 mr-2" />
          Back to New Goal
        </button>

        <div className="bg-white rounded-lg shadow-md p-6">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h1 className="text-2xl font-bold text-gray-900 mb-2">Task Plan</h1>
              <p className="text-gray-600">{displayPlan.goal}</p>
            </div>
            <div className="flex items-center text-green-600">
              <CheckCircle className="h-5 w-5 mr-1" />
              <span className="text-sm font-medium">Completed</span>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
            <div className="flex items-center text-sm text-gray-600">
              <Clock className="h-4 w-4 mr-2" />
              <span>Created: {formatDate(displayPlan.created_at)}</span>
            </div>
            <div className="flex items-center text-sm text-gray-600">
              <Clock className="h-4 w-4 mr-2" />
              <span>Processing: {formatProcessingTime(displayPlan.processing_time)}</span>
            </div>
            <div className="flex items-center text-sm text-gray-600">
              <Wrench className="h-4 w-4 mr-2" />
              <span>Tools: {displayPlan.tools_used || 'None'}</span>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Initial Outline</h2>
          <div className="prose prose-sm max-w-none">
            <pre className="whitespace-pre-wrap text-gray-700 bg-gray-50 p-4 rounded-md">
              {displayPlan.outline}
            </pre>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Enriched Plan</h2>
          <div className="prose prose-sm max-w-none">
            <pre className="whitespace-pre-wrap text-gray-700 bg-gray-50 p-4 rounded-md">
              {displayPlan.enriched_plan}
            </pre>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ViewPlan
