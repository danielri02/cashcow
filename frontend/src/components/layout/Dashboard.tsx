import { Container, Typography } from "@mui/material"
import AppHeader from "./AppHeader"
import Sidebar from "./Sidebar"


function Dashboard() {
    return <>
        <AppHeader />
        <Container maxWidth="lg" sx={{ mt: 4 }}>
            <Typography variant='h5' component="h2" gutterBottom>
                Overview
            </Typography>
        </Container>
        <Sidebar />
    </>
}

export default Dashboard