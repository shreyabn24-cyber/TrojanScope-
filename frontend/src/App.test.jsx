import { describe, expect, it } from 'vitest'
import { fireEvent, render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import App from './App.jsx'

function mount(path='/') { window.history.pushState({}, '', path); return render(<BrowserRouter><App/></BrowserRouter>) }

describe('TrojanScope UI',()=>{
  it('states that the project has no results',()=>{mount();expect(screen.getByText(/Development starting\. No results yet\./)).toBeInTheDocument()})
  it('shows synthetic data warning on demo',()=>{mount('/demo');expect(screen.getByText(/Illustrative synthetic data, not a model result\./)).toBeInTheDocument();expect(screen.getByLabelText(/Add hidden pattern/)).toBeInTheDocument()})
  it('filters resource cards by search',()=>{mount('/resources');const search=screen.getByLabelText('Search resources');fireEvent.change(search,{target:{value:'FastAPI'}});expect(screen.getByText('FastAPI documentation')).toBeInTheDocument();expect(screen.queryByText('Python documentation')).not.toBeInTheDocument()})
})
