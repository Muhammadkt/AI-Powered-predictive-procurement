import React, {useState} from 'react'
import { negotiate } from '../api'

export default function NegotiationSimulator({supplier}){
  const [buyerTarget, setBuyerTarget] = useState(90)
  const [supplierBid, setSupplierBid] = useState(110)
  const [result, setResult] = useState(null)

  const run = async () => {
    const r = await negotiate({supplier_bid: supplierBid, buyer_target: buyerTarget, supplier_id: supplier?.supplier_id})
    setResult(r)
  }

  return (
    <div>
      <div>
        <label>Buyer target: <input value={buyerTarget} onChange={e=>setBuyerTarget(Number(e.target.value))} /></label>
      </div>
      <div>
        <label>Supplier bid: <input value={supplierBid} onChange={e=>setSupplierBid(Number(e.target.value))} /></label>
      </div>
      <button onClick={run}>Run</button>
      {result && <div>Deal price: {result.deal_price}</div>}
    </div>
  )
}
