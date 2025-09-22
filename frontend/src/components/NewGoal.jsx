import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Send, Loader2 } from 'lucide-react'
import axios from 'axios'

function NewGoal({ setCurrentPlan }) {
  const [goal, setGoal] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!goal.trim()) return

    setIsLoading(true)
    setError('')

    try {
      const response = await axios.post('http://localhost:8000/plans', { goal: goal.trim() })
      setCurrentPlan(response.data)
      navigate('/plan')
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create plan')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-lg shadow-md p-6">
        <h1 className="text-2xl font-bold text-gray-900 mb-2">Create New Task Plan</h1>
        <p className="text-gray-600 mb-6">
          Describe your goal and let the AI create a comprehensive plan with research and analysis.
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label htmlFor="goal" className="block text-sm font-medium text-gray-700 mb-2">
              What would you like to accomplish?
            </label>
            <textarea
              id="goal"
              value={goal}
              onChange={(e) => setGoal(e.target.value)}
              placeholder="e.g., Plan a trip to Japan, Research electric cars under $30k, Learn Python for data science..."
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-primary-500 focus:border-primary-500"
              rows={4}
              disabled={isLoading}
            />
          </div>

          {error && (
            <div className="bg-red-50 border border-red-200 rounded-md p-3">
              <p className="text-red-800 text-sm">{error}</p>
            </div>
          )}

          <button
            type="submit"
            disabled={isLoading || !goal.trim()}
            className="w-full flex items-center justify-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {isLoading ? (
              <>
                <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                Creating Plan...
              </>
            ) : (
              <>
                <Send className="h-4 w-4 mr-2" />
                Create Plan
              </>
            )}
          </button>
        </form>

        <div className="mt-6 p-4 bg-blue-50 rounded-md">
          <h3 className="text-sm font-medium text-blue-900 mb-2">Example Goals:</h3>
          <ul className="text-sm text-blue-800 space-y-1">
            <li>• "Research the best smartphones under $500 with good cameras"</li>
            <li>• "Plan a weekend hiking trip to nearby mountains"</li>
            <li>• "Learn React.js for frontend development"</li>
            <li>• "Find healthy meal prep recipes for weight loss"</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default NewGoal
