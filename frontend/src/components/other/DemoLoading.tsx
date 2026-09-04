// const columns: GridColDef[] = [
//     { field: "id", headerName: "ID", flex: 1, type: "number",
//         renderCell: (params) => (<Link to={`/atms/${params.row.id}`}>{params.value}</Link>)
//     },
//     { field: "branch_id", headerName: "Branch ID", flex: 1, type: "number" },
//     { field: "serial_number", headerName: "Serial Number", flex: 2, type: "string" },
//     { field: "model", headerName: "Model", flex: 1, type: "string" },
//     { field: "cash_level", headerName: "Cash Level", flex: 2, type: "number" },
//     { field: "status", headerName: "Status", flex: 2, type: "string" },
// ]

// function DemoLoading() {
//     const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms))

//     const [atms, setAtms] = useState([])
//     const [loading, setLoading] = useState(true)
//     const [error, setError] = useState<any>(null)


//     useEffect(() => {
//         async function fetchAtms() {
//             setLoading(true)
//             setError(null)
//             try {
//                 await sleep(10_000)
//                 const response = await apiClient.get("/atms")
//                 setAtms(response.data)
//             }
//             catch (error) {
//                 setError(error)
//             }
//             finally {
//                 setLoading(false)
//             }
//         }
//         fetchAtms()
//     }, [])

//     if (loading) {
//         return <CircularProgress />
//     }
//     if (error) {
//         return <Alert severity="error">{error}</Alert>
//     }

//     return <>
//         <Box sx={{width:"100%"}}>
//             <DataGrid rows={atms} columns={columns} getRowId={(row) => row.id} />
//         </Box>
//     </>
// }