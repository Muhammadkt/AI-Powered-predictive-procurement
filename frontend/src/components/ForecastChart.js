import React from 'react'

export default function ForecastChart({data}){
  if(!data || data.length===0) return <div>No forecast available</div>
  return (
    <div>
      <ol>
        {data.map(d=> <li key={d.ds}>{d.ds}: {Number(d.yhat).toFixed(2)}</li>)}
      </ol>
    </div>
  )
}
