import { Container, Typography } from "@mui/material"
import AtmDataGrid from "../atm/AtmDataGrid"


function Dashboard() {
    return <>
        <Container maxWidth="lg" sx={{ mt: 4 }}>
            <Typography variant='h5' component="h2" gutterBottom>
                Overview
            </Typography>
            <AtmDataGrid/>
        </Container>
    </>
}

export default Dashboard