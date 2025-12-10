import React, {useEffect, useState} from 'react'
import { fetchForecast, fetchSuppliers, negotiate, fetchSupplierList } from '../api'
import ForecastChart from './ForecastChart'
import SupplierList from './SupplierList'

export default function Dashboard(){
  const [forecast, setForecast] = useState([])
  const [suppliers, setSuppliers] = useState([])
  const [supplierList, setSupplierList] = useState([])

  useEffect(()=>{
    const cat = 'industrial'
    fetchForecast(cat).then(d=> setForecast(d.forecast || []))
    fetchSuppliers(cat).then(d=> setSuppliers(d || []))
    fetchSupplierList().then(d=> setSupplierList(d || []))
  }, [])

  const runNeg = async (supplier) => {
    const r = await negotiate({supplier_bid:120, buyer_target:100, supplier_id: supplier?.supplier_id})
    alert('Simulated deal price: ' + (r.deal_price||'N/A'))
  }

  return (
    <div>
      <div className="card">
        <h2>Procurement Overview</h2>
        <p>Category: industrial</p>
      </div>

      <div className="card">
        <h3>Forecast</h3>
        <ForecastChart data={forecast} />
      </div>

      <div className="card">
        <h3>Recommended Suppliers</h3>
        <SupplierList suppliers={suppliers} onNegotiate={runNeg} />
      </div>

      <div className="card">
        <h3>All Suppliers</h3>
        <ul>
          {supplierList.map(s => <li key={s.supplier_id}>{s.name} - {s.region}</li>)}
        </ul>
      </div>
    </div>
  )
}
