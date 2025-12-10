import React from 'react'

export default function SupplierList({suppliers, onNegotiate}){
  if(!suppliers || suppliers.length===0) return <div>No suppliers yet</div>
  return (
    <div>
      <ul>
        {suppliers.map(s => (
          <li key={s.supplier_id} style={{marginBottom:8}}>
            <b>{s.name}</b> — score: {Number(s.score).toFixed(2)} &nbsp;
            <button onClick={()=> onNegotiate(s)}>Simulate Negotiation</button>
          </li>
        ))}
      </ul>
    </div>
  )
}
