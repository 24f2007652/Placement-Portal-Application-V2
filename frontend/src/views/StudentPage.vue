<script setup>
import student_update from '@/components/student_update.vue'
import axios from 'axios';

</script>
<template>

    <h1>Student Dashboard</h1>
    <student_update 
    v-if = "updateToggle"
    :student = "student"
    />
    <button class="btn btn-primary" @click="toggleUpdateForm()">Update Profile</button>

    
    
    <!-- <h2>Ongoing Drives</h2>
    <table class="table table-bordered">
        <thead>
            <tr>
                <th>Company Name</th>
                <th>Job Role</th>
                <th>Job Description</th>
                <th>Salary</th>
                <th>Skills Required</th>
                <th>CGPA</th>
                <th>Year</th>
                <th>Branch</th>
                <td>Application Deadline</td>
                <td>Action</td>
            </tr>

            
        </thead>
        <tbody>
            <tr v-for="placement in placements" :key="placement.placement_id">
                <td>{{ placement.company_name }}</td>
                <td>{{ placement.job_title }}</td>
                <td>{{ placement.job_description }}</td>
                <td>{{ placement.job_salary }}</td>
                <td>{{ placement.skills_required }}</td>
                <td>{{ placement.cgpa }}</td>
                <td>{{ placement.year }}</td>
                <td>{{ placement.branch }}</td>
                <td>{{ placement.application_deadline }}</td>
                <td>
                    <button class="btn btn-success" @click="apply_application(placement.cgpa, placement.year, placement.branch)">Apply</button>
                </td>
            </tr>
        </tbody>
    </table> -->
</template>

<script>
export default{


    data(){
        return{
            updateToggle : false,
            student: {},
            // student_id : '',
            applications : [],
            placements : []
        }
    },  
    methods:{
        checkUser(){
            const role = localStorage.getItem('role');

            if(role!='student'){
                alert("You are not an student!")
                this.$router.push('/login')
            }

        },

        async getDetails(){
            const token = localStorage.getItem('token');

            const response = await axios.get("http://127.0.0.1:5000/student" ,{
                headers : {
                    Authorization : `Bearer ${token}`,
                },
            })

            const data = response.data;
            this.student = data.student;
            this.applications = data.applications;
            this.placements= data.placements;


        },

        toggleUpdateForm(){
            this.updateToggle = ! this.updateToggle;
        },

        async apply_application(cgpa, year, branch){
            
            const token = localStorage.getItem('token');

            if (this.student.CGPA < cgpa) {
                alert("You are not eligible for this placement!")
                return;
            }

        }
    },
    mounted(){
        this.checkUser();
        this.getDetails();
    },
    
    computed : {
        filteredPLacements(){
            
        }
    }
}


</script>