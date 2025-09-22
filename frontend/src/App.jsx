import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { useState } from 'react'
import Header from './components/Header'
import NewGoal from './components/NewGoal'
import ViewPlan from './components/ViewPlan'
import History from './components/History'

function App() {
  const [currentPlan, setCurrentPlan] = useState(null)

  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Header />
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<NewGoal setCurrentPlan={setCurrentPlan} />} />
            <Route path="/plan" element={<ViewPlan plan={currentPlan} />} />
            <Route path="/history" element={<History />} />
          </Routes>
        </main>
      </div>
    </Router>
  )
}

export default App
