const API_BASE = process.env.REACT_APP_API_BASE || 'http://localhost:8000/api'

export async function fetchForecast(category){
  const res = await fetch(`${API_BASE}/forecast/?category=${encodeURIComponent(category)}`)
  return res.json()
}

export async function fetchSuppliers(category, k=5){
  const res = await fetch(`${API_BASE}/supplier_recommend/?category=${encodeURIComponent(category)}&k=${k}`)
  return res.json()
}

export async function fetchSupplierList(){
  const res = await fetch(`${API_BASE}/suppliers/`)
  return res.json()
}

export async function fetchOrders(){
  const res = await fetch(`${API_BASE}/orders/`)
  return res.json()
}

export async function negotiate(payload){
  const res = await fetch(`${API_BASE}/negotiation_sim/`, {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(payload)
  })
  return res.json()
}
