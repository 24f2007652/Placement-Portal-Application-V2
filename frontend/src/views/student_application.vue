<template>

    <div class="container">
    <div class=" card mt-5">

                <div class="card-header bg-secondary bg-gradient" style="--bs-bg-opacity: .3;">
                    <h3> Student Details</h3>
                    <span class="badge text-uppercase " v-bind:class="{
                        'bg-success': application.status === 'approved' || application.status === 'shortlisted',
                        'bg-warning': application.status === 'pending',
                        'bg-danger': application.status === 'rejected'
                    }">
                        {{ application.status }}
                    </span>
                </div>
                <div class="card-body">
                    <div class="row">
                        <div class="col-3">
                            <p>
                                <div class="small text-muted">Student Name</div>
                                <div>{{ application.student_name }}</div>
                            </p>
                        </div>
                        <div class="col-3">
                            <p>
                                <div class="small text-muted">Student Education</div>
                                <div>{{ application.student_education }}</div>
                            </p>
                        </div>
                        <div class="col-3">
                            <p>
                                <div class="small text-muted">Student Branch</div>
                                <div>{{ application.student_branch }}</div>
                            </p>
                        </div>
                    </div>
                    <div class="row">
                        <div class="col-3">
                            <p>
                            <div class="small text-muted">Student CGPA</div>
                            <div>{{ application.student_cgpa }}</div>
                            </p>
                        </div>
                       
                        <div class="col-3">
                            <p>
                            <div class="small text-muted">Student Year</div>
                            <div>{{ application.student_year }}</div>
                            </p>
                        </div>
                        <div class="col-3">
                            <p>
                            <div class="small text-muted mb-2">Resume</div>
                            <button @click="viewResume(application.resume_link)" class='btn btn-primary'>
                                View Resume
                            </button> 
                            </p>
                        </div>

                    </div>
                    <div>
                        <form class="row" @submit.prevent="updateStatus(application.application_id)">
                            <div class="col-2">
                                    <label class=" mb-3">Application Status</label>
                                    <select class="form-control form-select mb-3" v-model="application_selected_status">
                                        <option disabled value="">Select Status</option>
                                        <option v-for="option in status_options" :value="option">
                                            {{ option }}
                                        </option>
                                    </select>
                            </div>
                            <div class="col-2" v-if="application_selected_status === 'shortlisted'">
                                
                                    <label class="mb-3">Interview Date</label>
                                    <input type="date" v-model="interview_date" class="form-control mb-3" />
                                

                            </div>

                            <div class="col-3 ">
                                <label class=" mb-3">Feedback</label>
                                <input type="text" v-model="application_feedback" class="form-control mb-3" placeholder="Enter feedback" />
                            </div>

                            <div class="row">
                                <div class="col-3 " v-if="application_selected_status === 'placed' || application_selected_status === 'approved'">
                                    <div>
                                        <label class=" mb-2">Offer Letter </label><br />
                                        <input class="form-control mb-3" type="file" @change="selectFile" required />
                                    </div>
                                </div>
                            </div>
                            <div class="row">
                                <div class="col-3">
                                    <button type="submit" class="btn btn-primary mt-3"">Update Status</button>

                                </div>
                            </div>

                        </form>

                    </div>


                </div>

            </div>
    </div>
    

    

</template>




<script>
import axios from 'axios'
export default {
    data() {
        return {
            application: {},
            status_options: [],
            application_selected_status: '',
            application_feedback: '',
            interview_date: '',
            offer_letter_link: null,
        }
    },

    methods: {
        async getdetails() {
            const token = localStorage.getItem('token')
            const application_id = localStorage.getItem('application_id')


            const response = await axios.get(`http://localhost:5000/application/${application_id}`, {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            })

            const data = response.data
            this.application = data.application
            this.application_feedback = data.application.application_feedback
            this.status_options = data.status_options
        },

        async updateStatus(application_id) {
            try {

                const token = localStorage.getItem('token');

                if (this.interview_date === '') {
                    this.interview_date = '';
                }
                else {
                    this.interview_date = this.interview_date.toString()
                }
                if (this.application_feedback === '') {
                    this.application_feedback = null
                }
                const payload = new FormData();
                payload.append('status', this.application_selected_status);
                payload.append('feedback', this.application_feedback);
                payload.append('interview_date', this.interview_date);

                payload.append('offer_letter', this.offer_letter_link);

                const response = await axios.put(`http://localhost:5000/application/${application_id}`, payload, {
                    headers: {
                        Authorization: `Bearer ${token}`,
                        'Content-Type': 'multipart/form-data',
                    }
                });

                this.$router.push('company')
            } catch (error) {
                console.error('Error updating status:', error);
            }
        },

        viewResume(path) {
            window.open(`http://127.0.0.1:5000/${path}`, "_blank")
        },
        selectFile(e) {
            this.offer_letter_link = e.target.files[0]
        }


    },

    mounted() {
        this.getdetails()
    }
}




</script>