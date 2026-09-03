
import { BrowserRouter, Route, Routes } from 'react-router'
import './App.css'
import Dashboard from './components/layout/Dashboard'
import AtmDetail from './components/atm/AtmDetail'
import AppLayout from './components/layout/AppLayout'


function App() {
  return <>
    <BrowserRouter>
      <Routes>
        <Route element={<AppLayout />}>
          <Route path="/" element={<Dashboard />} />
          <Route path="/atms/:id" element={<AtmDetail />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </>
}

export default App
