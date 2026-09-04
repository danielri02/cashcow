// import { useEffect, useState } from "react"
// import { useParams } from "react-router"
// import apiClient from "../../api/client"
// import DetailField from "../reusable/DetailField"
// import { atmStatusValues, type Atm } from "../../interfaces/Atm"


// function AtmDetail() {
//     const { id } = useParams()
//     const [loading, setLoading] = useState(true)
//     const [atm, setAtm] = useState<Atm | null>(null)
//     const [savedAtm, setSavedAtm] = useState<Atm | null>(null)

//     useEffect(() => {
//         async function fetchAtm() {
//             try {
//                 const response = await apiClient.get(`/atms/${id}`)
//                 setAtm(response.data)
//                 setSavedAtm(response.data)
//             }
//             catch (error) {
//             }
//             finally {
//                 setLoading(false)
//             }
//         }
//         fetchAtm()
//     }, [])

//     function setField(name: string, value: any) {
//         setAtm(prev => ({ ...prev, [name]: value }))
//     }


//     if (loading || atm === null) {
//         return <></>
//     }

//     return <>
//         <DetailField name="id" label="ID" dataType="int" value={atm.id} savedValue={savedAtm?.id} editable={true} onChange={setField} />
//         <DetailField name="serial_number" label="Serial Number" dataType="string" value={atm.serial_number} savedValue={savedAtm?.serial_number} editable={true} onChange={setField} />
//         <DetailField name="status" label="Status" dataType="enum" enumValues={atmStatusValues} value={atm.status} savedValue={savedAtm?.status} editable={true} onChange={setField} />
//     </>
// }

// export default AtmDetail