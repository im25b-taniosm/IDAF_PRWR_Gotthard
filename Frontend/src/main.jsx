import {StrictMode} from 'react'
import {createRoot} from 'react-dom/client'
import Chronology from './Komponente/Chronologie.jsx'

createRoot(document.getElementById('timeline-root')).render(
    <StrictMode>
        <Chronology/>
    </StrictMode>
)