<template>
  <div class="container">
    <h1>Admin Dashboard</h1>
    


    <div class="row row-cols-1 row-cols-md-4 g-4 mb-4">
      <div class="col">
        <div class="card">
          <div class="card-header">
            <h5 class="card-title">Total Companies</h5>
          </div>
          <div class="card-body">
            <h5 class="card-title">{{ total_companies }}</h5>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card">
          <div class="card-header">
            <h5 class="card-title">Total Students</h5>
          </div>
          <div class="card-body">
            <h5 class="card-title">{{ total_students }}</h5>
          </div>
        </div>
      </div>
      <div class="col">
        <div class="card">
          <div class="card-header">
            <h5 class="card-title">Total Application</h5>
          </div>
          <div class="card-body">
            <h5 class="card-title">{{ total_applications }}</h5>
          </div>
        </div>
      </div>
      <div class="col">
        <div class="card">
          <div class="card-header">
            <h5 class="card-title">Total Job Positions</h5>
          </div>
          <div class="card-body">
            <h5 class="card-title">{{ total_job_positions }}</h5>
          </div>
        </div>
      </div>
    </div>

    <h2>Companies</h2>
    <input
      class="form-control mb-3"
      type="text"
      v-model="search_company"
      placeholder="Search company ... "
    />
    <table class="table table-bordered table-responsive table-hover">
      <thead class="table-dark">
        <tr>
          <th>Company ID</th>
          <th>Company Name</th>
          <th>HR Contact</th>
          <th>Profile</th>
          <th>Approval Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="company in filteredCompanies" :key="company.company_id" :class="{ 
                'table-success': company.approval_status === 'approved' , 
                'table-warning': company.approval_status === 'pending', 
                'table-danger': company.approval_status === 'rejected' 
                }">
          <td>{{ company.company_id }}</td>
          <td>{{ company.company_name }}</td>
          <td>{{ company.hr_contact }}</td>
          <td>{{ company.profile }}</td>

          <td>
            <select
              @change="toggleCompanyApproval(company, $event)"
              :value="company.approval_status"
              class="form-select"
            >
              <option value="pending" class="form-option">Pending</option>
              <option value="approved">Approved</option>
              <option value="rejected">Rejected</option>
            </select>
          </td>
          <td>
            <button @click="toggleCompanyBlacklist(company)" class="btn btn-danger me-4">
              {{ company.blacklist_status ? 'Unblacklist' : 'Blacklist' }}
            </button>
          </td>
        </tr>
      </tbody>
    </table>
    <p v-if="filteredCompanies.length === 0">No companies found.</p>

    <br />
    <br />

    <h2>Students</h2>
    <input
      class="form-control mb-3"
      type="text"
      v-model="search_student"
      placeholder="Search student ... "
    />
    <table class="table table-bordered table-responsive table-hover">
      <thead class="table-dark">
        <tr>
          <th>Student ID</th>
          <th>Student Name</th>
          <th>Branch</th>
          <th>Blacklist Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="student in filteredStudents" :key="student.student_id" :class="{ 
                'table-danger': student.blacklist_status === true, 
                'table-success': student.blacklist_status === false
                }">
          <td>{{ student.student_id }}</td>
          <td>{{ student.student_name }}</td>
          <td class="text-uppercase">{{ student.branch }}</td>
          <td>
            <button @click="toggleStudentBlacklist(student)" class="btn btn-danger me-4">
              {{ student.blacklist_status ? 'Unblacklist' : 'Blacklist' }}
            </button>

            <button @click="student_details(student.student_id)" class="btn btn-primary">
              View Details
            </button>
          </td>
        </tr>
      </tbody>
    </table>
    <p v-if="filteredStudents.length === 0">No students found.</p>

    <h2>Drives</h2>
    <table class="table table-bordered table-responsive table-hover">
      <thead class="table-dark">
        <tr>
          <th>Placement ID</th>
          <th>Company ID</th>
          <th>Job Title</th>
          <th>Job Description</th>
          <th>Salary</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="placement in placements" :key="placement.placement_id">
          <td>{{ placement.placement_id }}</td>
          <td>{{ placement.company_id }}</td>
          <td>{{ placement.job_title }}</td>
          <td>{{ placement.job_description }}</td>
          <td>{{ placement.job_salary }}</td>
          <td>
            <button @click="blacklistPlacement(placement.placement_id, placement.blacklist_status)" class="btn btn-danger m-2">
              {{ placement.blacklist_status ? 'Unblacklist' : 'Blacklist' }}
            </button>
          </td>
        </tr>
      </tbody>
    </table>

    <h2>Applications History</h2>
    <table class="table table-bordered table-responsive table-hover">
      <thead class="table-dark">
        <tr>
          <th>Application ID</th>
          <th>Placement ID</th>
          <th>Company Name</th>
          <th>Student Name</th>
          <th>Job Title</th>
          <th>Created Date</th>
          <th>Status</th>
          <th>Cancellation Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="application in applications" :key="application.application_id" 
        :class="{ 
                'table-success': application.status === 'approved' || application.status === 'shortlisted', 
                'table-warning': application.status === 'pending', 
                'table-danger': application.status === 'rejected' 
                }">
          <td>{{ application.application_id }}</td>
          <td>{{ application.placement_id }}</td>
          <td>{{ application.company_name }}</td> 
          <td>{{ application.student_name }}</td>
          <td>{{ application.job_title }}</td>
          <td>{{ application.date }}</td>
          <td >
            <span class="badge text-uppercase " 
            :class="{ 
                'bg-success': application.status === 'approved' || application.status === 'shortlisted', 
                'bg-warning': application.status === 'pending', 
                'bg-danger': application.status === 'rejected' 
                }">
                {{ application.status }}
            </span>
          </td>
          <td class="text-center">
            <span class="text-uppercase" :class="application.blacklist_status ? 'badge bg-danger' : 'badge bg-success'">
              {{ application.blacklist_status ? 'Cancelled' : 'Active' }}
            </span>
          </td>        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      companies: [],
      students: [],
      placements: [],
      applications: [],
      total_companies: 0,
      total_students: 0,
      total_applications: 0,
      total_job_positions: 0,
      search_company: '',
      search_student: '',
    }
  },
  methods: {
    checkUser() {
      const role = localStorage.getItem('role')

      if (role != 'admin') {
        alert('You are not an admin!')
        this.$router.push('/login')
      }
    },

    async getdetails() {
      const token = localStorage.getItem('token')
      const response = await axios.get('http://127.0.0.1:5000/admin', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      const data = response.data
      this.companies = data.companies
      this.students = data.students
      this.placements = data.placements
      this.applications = data.applications
      this.total_companies = data.total_companies
      this.total_students = data.total_students
      this.total_applications = data.total_applications
      this.total_job_positions = data.total_job_positions
    },

    async toggleCompanyApproval(company, event) {
      try {
        const token = localStorage.getItem('token')
        const newStatus = event.target.value

        const response = await axios.put(
          `http://127.0.0.1:5000/admin/company/${company.company_id}`,
          { approval_status: newStatus },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        )

        company.approval_status = newStatus
        alert('Status updated successfully!')
        this.getdetails()
      } catch (error) {
        console.error('Error updating the approval status ', error)
        alert('Error updating the approval status')
      }
    },

    async toggleCompanyBlacklist(company) {
      try {
        const token = localStorage.getItem('token')
        const newblacklistStatus = !company.blacklist_status

        const response = await axios.put(
          `http://127.0.0.1:5000/company/${company.company_id}`,
          {
            blacklist_status: newblacklistStatus,
          },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        )

        company.blacklist_status = newblacklistStatus
        alert(`Company ${newblacklistStatus ? 'blacklisted' : 'unblacklisted'} successfully!`)
        this.getdetails()
      } catch (error) {
        console.error('Error updating blacklist status: ', error)
        alert('Error updating blacklist status!')
      }
    },

    async toggleStudentBlacklist(student) {
      try {
        const token = localStorage.getItem('token')
        const newblacklistStatus = !student.blacklist_status

        const response = await axios.put(
          `http://127.0.0.1:5000/student/${student.student_id}`,
          {
            blacklist_status: newblacklistStatus,
          },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        )

        student.blacklist_status = newblacklistStatus
        alert(`Student ${newblacklistStatus ? 'blacklisted' : 'unblacklisted'} successfully!`)
      } catch (error) {
        console.error('Error updating blacklist status: ', error)
        alert('Error updating blacklist status!')
      }
    },

    async blacklistPlacement(placement_id, blacklist_status) {
      try {
        const token = localStorage.getItem('token')
        const newBlacklistStatus = !blacklist_status
        const response = await axios.put(`http://127.0.0.1:5000/placement/${placement_id}`, {
          blacklist_status: newBlacklistStatus,
        }, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })
        //alert('Placement blacklisted successfully!')
        this.getdetails()
      } catch (error) {
        console.error('Error blacklisting placement: ', error)
        alert('Error blacklisting placement!')
      }
    },

    student_details(fetched_student_id) {
      const current_student_id = localStorage.setItem('current_student_id', fetched_student_id)
      this.$router.push('admin_student_details')
    },
  },

  computed: {
    filteredCompanies() {
      if (!this.search_company) {
        return this.companies
      }
      const lowerCaseSearch = this.search_company.toLowerCase()
      return this.companies.filter((company) => {
        return company.company_name.toLowerCase().includes(lowerCaseSearch) ||
        company.profile.toLowerCase().includes(lowerCaseSearch) 
      })
    },

    filteredStudents() {
      if (!this.search_student) {
        return this.students
      }
      const lowerCaseSearch = this.search_student.toLowerCase()
      return this.students.filter((student) => {
        return (
          student.student_name.toLowerCase().includes(lowerCaseSearch) ||
          student.branch.toLowerCase().includes(lowerCaseSearch)
        )
      })
    },
  },
  mounted() {
    this.checkUser()
    this.getdetails()
  },
}
</script>
