<template>

<div class = "container">
    <form @submit.prevent="update()" class = "form-group">
      <div>
        <label>Name </label><br />
        <input class="form-control"type="text" v-model="formdata.student_name" required />
      </div>
      <div>
        <label>Branch </label><br />
        <input class="form-control" type="text" v-model="formdata.branch" required />
      </div>
      <div>
        <label>Education </label><br />
        <input class="form-control" type="text" v-model="formdata.education" required />
      </div>
      <div>
        <label>Skills </label><br />
        <input class="form-control" type="text" v-model="formdata.skills" required />
      </div>
      <div>
        <label>Resume Link </label><br />
        <input class="form-control mb-3" type="file" @change="selectFile" required />
      </div>
      <button class="btn btn-primary mt-3"type="submit">Submit</button>
    </form>
    <br />
</div>


</template>




<script>
import axios from 'axios';
export default{


    data(){

        return{
            formdata: {
                student_name: this.student.student_name,
                branch: this.student.branch,
                education: this.student.education,
                skills: this.student.skills,
                resume_link: null,
            },
            student_id: this.student.student_id,
        }
    },
    props : ['student'],
    methods:{
        
        async update(){
            const token = localStorage.getItem('token');
            const payload = new FormData();
            payload.append('student_name', this.formdata.student_name);
            payload.append('branch', this.formdata.branch);
            payload.append('education', this.formdata.education);
            payload.append('skills', this.formdata.skills);
            payload.append('resume_link', this.formdata.resume_link);

            const response = await axios.put(`http://127.0.0.1:5000/student/${this.student_id}` ,
            payload,
        
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                        'Content-Type': 'multipart/form-data',

                    },
                },
                
            )

        },

        selectFile(e){
            this.formdata.resume_link = e.target.files[0]
        }, 



    }





}




</script>