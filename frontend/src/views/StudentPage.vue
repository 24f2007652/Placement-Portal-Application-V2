<script setup>
import student_update from '@/components/student_update.vue'
import student_application from '@/components/student_application_details.vue'
</script>
<template>
  <div class="container">
    <h1>Student Dashboard</h1>
    <h3>Welcome {{ student.student_name }}</h3>
    <div class="card mb-5">
        <div class="card-header bg-secondary bg-gradient" style="--bs-bg-opacity: .3;">

            <h4 >
                Student Details 
            </h4>
            
        </div>
        <div class="card-body">

            <p>
                 <div class="small text-muted">Student CGPA</div>
                <div>{{ student.CGPA }}</div>
            </p>
            <p>
                <div class="small text-muted">Student Education</div>
                <div>{{ student.education }}</div>
            </p>
            <p>
                <div class="small text-muted">Student Branch</div>
                <div>{{ student.branch }}</div>
            </p>
            <p>
                <div class="small text-muted">Student Skills</div>
                <div>{{ student.skills }}</div>
            </p>
            <p>
                <div class="small text-muted">Student Year</div>
                <div>{{ student.year }}</div>
            </p>

            <p>
              <button @click="viewResume(student.resume_link)"class='btn btn-primary'>
                  View Resume
              </button> <br>
            </p>

            <p>
              <button class="btn btn-primary" @click="exportApplications(student.student_id)">
                Export Application
              </button>
            </p>
            
        
        </div>
    </div>
    <student_update v-if="updateToggle" :student="student" :branches="branches" @student_updated="handlestudentupdate()" />
    <button class="btn btn-primary" @click="toggleUpdateForm()">Update Profile</button>


    <h2>Ongoing Drives</h2>
    <input
      class="form-control"
      type="text"
      v-model="search_placement"
      placeholder="Search placement ... "
    />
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
          <th>Application Deadline</th>
          <th>Status</th> 
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="placement in filteredPLacements" :key="placement.placement_id">
          <td>{{ placement.company_name }}</td>
          <td>{{ placement.job_title }}</td>
          <td>{{ placement.job_description }}</td>
          <td>{{ placement.job_salary }}</td>
          <td>{{ placement.skill_required }}</td>
          <td>{{ placement.CGPA }}</td>
          <td>{{ placement.year }}</td>
          <td>{{ placement.branch }}</td>
          <td>{{ placement.application_deadline }}</td>
          <td>{{ placement.status ? 'Open' : 'Closed' }}</td>
          <td v-if="placement.status">
            <button class="btn btn-success" @click="apply_application(placement.placement_id)">
              Apply
            </button>
          </td>
          <td v-else>
            <button class="btn btn-secondary" disabled>
              Closed
            </button>
          
          </td>
        </tr>
      </tbody>
    </table>

    <h2>Applications</h2>
    <table class="table table-bordered">
      <thead>
        <tr>
          <!-- <th>Application ID</th> -->
          <th>Company Name</th>
          <th>Job Title</th>
          <th>Cancellation Status</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="application in applications" :key="application.application_id">
          <!-- <td>{{ application.application_id }}</td> -->
          <td>{{ application.company_name }}</td>
          <td>{{ application.job_title }}</td>
          <td class="text-center">
            <span :class="application.blacklist_status ? 'badge bg-danger' : 'badge bg-success'">
              {{ application.blacklist_status ? 'Cancelled' : 'Active' }}
            </span>
          </td>
          <td>
            <button
              class="btn btn-primary m-2"
              @click="toggleStudentApplication(application.application_id)"
            >
              More Details
            </button>
            <button
              :class="application.blacklist_status ? 'btn btn-success' : 'btn btn-danger'"
              @click="cancelApplication(application.application_id, application.blacklist_status)"
            >
              {{application.blacklist_status ? 'Re-apply' : 'Cancel'}}
            </button>
          </td>
        </tr>
      </tbody>
    </table>

    <student_application
      v-if="toggle_student_application"
      :current_application="current_application"
    />
  </div>
</template>

<script>
import axios from 'axios'
export default {
  data() {
    return {
      updateToggle: false,
      student: {},
      student_id: '',
      applications: [],
      placements: [],
      search_placement: '',
      toggle_student_application: false,
      current_application: {},
      applied_placement_ids: [],
      branches:[],
      task_id: null,

    }
  },
  methods: {
    checkUser() {
      const role = localStorage.getItem('role')

      if (role != 'student') {
        alert('You are not an student!')
        this.$router.push('/login')
      }
    },

    async getDetails() {
      const token = localStorage.getItem('token')
      try {
        const response = await axios.get('http://127.0.0.1:5000/student', {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })

        const data = response.data
        this.student = data.student
        this.student_id = data.student.student_id
        this.applications = data.applications
        this.placements = data.placements
        this.applied_placement_ids = data.applied_placement_ids
        this.branches = data.branches
      } catch (error) {
        if (error.response && error.response.status === 403) {
          alert('You are blacklisted. Please contact the admin for further assistance.')
          this.$router.push('/login')
        } else {
          alert('Error fetching student details. Please try again later.')
        }
      }
    },

    toggleUpdateForm() {
      this.updateToggle = !this.updateToggle
    },


    async apply_application(selected_placement_id) {
      const token = localStorage.getItem('token')
      const flag= true

      
      if(this.applied_placement_ids.includes(selected_placement_id)){
        alert("You have already applied for this placement!")
        flag=false
        
      }
      else if(this.student.CGPA < this.placements.find(p => p.placement_id === selected_placement_id).CGPA){
        alert("Your CGPA is less than the required CGPA for this placement!")
        flag=false
      }

      
      if(flag==true){
        const response = await axios.post(
        'http://127.0.0.1:5000/application',
        {
          student_id: this.student_id,
          selected_placement_id: selected_placement_id,
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      )
      this.getDetails()
      }
      
    },

    toggleStudentApplication(current_application_id) {
      this.current_application = this.applications.find(
        (application) => application.application_id === current_application_id,
      )
      this.toggle_student_application = true;
    },

    viewResume(path) {
            window.open(`http://127.0.0.1:5000/${path}`, "_blank")
    },

    async exportApplications(current_student_id){
      const token = localStorage.getItem('token')
      const student_id = current_student_id

      try{
          const response = await axios.post(`http://127.0.0.1:5000/student/export/${student_id}`, 
          {}
          ,{
          headers: {
            Authorization: `Bearer ${token}`,
          },
          })

          this.task_id = response.data.task_id
          
          alert("Export started.")
          const timer = setInterval(async () => {
            const statusResponse = await axios.get(
              `http://127.0.0.1:5000/student/export/status/${this.task_id}`,
              {
                headers: {
                  Authorization: `Bearer ${token}`,
                },
              }
            );

            if (statusResponse.data.state === "SUCCESS") {
              clearInterval(timer);
              alert("CSV export completed!");
            }

            if (statusResponse.data.state === "FAILURE") {
              clearInterval(timer);
              alert("CSV export failed.");
            }
          }, 2000);

          


      }
      catch(error){
        console.error(error)
        alert("Failed to start export")
      }
       
    },

    async cancelApplication(current_application_id, current_status) {
      const token = localStorage.getItem('token')
      const status = !current_status
      try {
        await axios.put(
          `http://127.0.0.1:5000/application/${current_application_id}`,
          {
            status: status,
          },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );
        this.getDetails();
      } catch (error) {
        console.error(error);
        alert("Failed to cancel application");
      }
    },


    handlestudentupdate() {
      this.updateToggle = false
      this.getDetails()
    },

  },
  mounted() {
    this.checkUser()
    this.getDetails()
  },

  computed: {
    filteredPLacements() {
      if (!this.search_placement) {
        return this.placements
      }
      const lowerCaseSearch = this.search_placement.toLowerCase()

      return this.placements.filter((placement) => {
        return (
          placement.company_name.toLowerCase().includes(lowerCaseSearch) ||
          placement.job_title.toLowerCase().includes(lowerCaseSearch) ||
          placement.skill_required.toLowerCase().includes(lowerCaseSearch)
        )
      })
    },
  },
}
</script>
