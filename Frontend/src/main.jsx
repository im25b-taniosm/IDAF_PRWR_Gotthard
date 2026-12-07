import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import Chronologie from './Komponente/Chronologie.jsx'

createRoot(document.getElementById('timeline-root')).render(
    <StrictMode>
        <Chronologie />
    </StrictMode>
)