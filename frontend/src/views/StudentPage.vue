<script setup>
import student_update from '@/components/student_update.vue'
import student_application from '@/components/student_application_details.vue'
</script>
<template>
  <div class="container">
    <h1>Student Dashboard</h1>
    <h3>Welcome {{ student.student_name }}</h3>
    <student_update v-if="updateToggle" :student="student" />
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
          <td>Application Deadline</td>
          <td>Action</td>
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
          <td>
            <button class="btn btn-success" @click="apply_application(placement.placement_id)">
              Apply
            </button>
          </td>
        </tr>
      </tbody>
    </table>

    <h2>Current Applications</h2>
    <table class="table table-bordered">
      <thead>
        <tr>
          <!-- <th>Application ID</th> -->
          <th>Company Name</th>
          <th>Job Title</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="application in applications" :key="application.application_id">
          <!-- <td>{{ application.application_id }}</td> -->
          <td>{{ application.company_name }}</td>
          <td>{{ application.job_title }}</td>
          <td>
            <button
              class="btn btn-primary"
              @click="toggleStudentApplication(application.application_id)"
            >
              More Details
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
    },

    toggleUpdateForm() {
      this.updateToggle = !this.updateToggle
    },

    async apply_application(selected_placement_id) {
      const token = localStorage.getItem('token')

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
    },

    toggleStudentApplication(current_application_id) {
      this.current_application = this.applications.find(
        (application) => application.application_id === current_application_id,
      )
      this.toggle_student_application = true;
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
