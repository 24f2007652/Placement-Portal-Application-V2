<template>

<div class="container mt-5 mb-5 text-center">
    <h1>Placement Portal</h1>

    <p>
        A platform for students, companies, and administrators to manage the campus
        placement process efficiently.
    </p>

    <RouterLink to="/company_register" class="btn btn-primary me-2">
        Company Registeration
    </RouterLink>
    
    <RouterLink to="/student_register" class="btn btn-primary me-2">
        Student Registeration
    </RouterLink>

    <RouterLink to="/login" class="btn btn-success">
        Login
    </RouterLink>
</div>


<div class="container mt-5">
    <div class="row text-center">

        <div class="col-md-4">
            <h4>Students</h4>
            <p>Apply for placement drives and track applications.</p>
        </div>

        <div class="col-md-4">
            <h4>Companies</h4>
            <p>Post jobs and manage applicants.</p>
        </div>

        <div class="col-md-4">
            <h4>Admin</h4>
            <p>Manage users, companies, and placement activities.</p>
        </div>

    </div>
</div>


</template>




<script>

export default {
  
};
</script>