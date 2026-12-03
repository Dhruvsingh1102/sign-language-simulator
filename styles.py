import math

def page_setup():
    return """
    <style>

         /* Hide side toolbar buttons*/
        div[data-testid="stToolbar"] {
        visibility: hidden;
        height: 0%;
        position: fixed;
        }

        /* deccrease upper padding */
        .st-emotion-cache-gh2jqd {
            width: 100%;
            padding: 0rem 1rem 10rem;
            max-width: 46rem;
        }

        /* hide header */
        header {
        visibility: hidden;
        height: 0%;
        }

        /* add title in navbar */
        [data-testid="stSidebar"]::before {
            content: "🤟 Sign Language Simulator";
            display: block;
            padding: 1.25rem 1.25rem 0.25rem;
            font-size: 1.15rem;
            font-weight: 700;
            color: #2DD4BF;
        }

        /* placing log out button */
        .st-emotion-cache-hc3laj {
        position: fixed;
        top: 10px;
        right: 32.5px;
        }

        .st-emotion-cache-1u2dcfn {
        display:none;
        }

        [data-testid="stSidebarNavSeparator"]{
        display: none;
        }

       [data-testid="stSidebarNavItems"] {
            max-height: none;
        }
    </style>
    """

def hide_navbar():
    return """
    <style>
        .st-emotion-cache-j7qwjs {
            display:none;
        }
        </style>
    """

def unhide_nav_bar() :
    return """
    <style>
        .st-emotion-cache-j7qwjs {
            display:block;
        }
        </style>
    """

def page_with_webcam_video() :
    return """
        <style>

        img {
        border-radius: 1rem;
        height:450px;
        width:350px;
        }

        .video-container {
            position: relative;
            width: 100%;
            display: flex; /* Use flexbox */
            justify-content: center; /* Center horizontally */
            align-items: center; /* Center vertically */
            padding: 2rem;
        }

        .video-wrapper {
        background-color: white;
        display: inline-block;
        width: 350px;
        height: 450px;
        overflow: hidden;
        position: relative;
        border-radius: 1rem; 
        align-content : center;
        transform: scaleX(-1);
        }

        .video-wrapper video {
        width: 100%;
        z-index: 1; /* Ensure video is behind text */
        }


        .text-overlay {
            position: absolute; 
            left: 6%;
            bottom: -7%;;
            color: #0D9488;
            font-size:150px;
            z-index: 2;
            transform:scaleX(-1);
            text-align: center; /* center the text horizontally */
        }

        .video-wrapperquiz {
        background-color: white;
        width: 250px;
        height: 250px;
        overflow: hidden;
        position: relative;
        border-radius: 1rem;
        display: flex; /* Use flexbox */
        justify-content: center; /* Center horizontally */
        align-items: center; /* Center vertically */
        }

        .letterToFind {
        font-size: 190px;
        color: #2DD4BF;
        max-height: 20rem;
        text-align : center;
        }

        .progress-text {
        margin-top: 10px;
        text-align: center;
        }

        .progress-container {
        width: 100%;
        height: 2rem; 
        background-color: #1E293B;
        border: 1px solid #0D9488;
        border-radius: 5rem;
        position: relative;
        }

        .progress-bar {
        background: linear-gradient(90deg, #0D9488 0%, #2DD4BF 100%); 
        height: 100%;
        border-radius: 5rem;
        width: 0;
        transition: width 0.3s ease-in-out;
        text-align: center;
        color: #0F172A;
        font-size: 20px;
        font-weight: bold;
        line-height: 2rem;
        box-shadow: 0 0 12px rgba(45, 212, 191, 0.35);
        }

        /* quiz question */
        .question-text {
        font-family: 'Arial', sans-serif;
        font-size: 18px;
        color: #ffff;
        text-align: center;
        margin-bottom: 20px;
        }

        /* button */
        .st-emotion-cache-11to1yi {
        width: 100%;
        }   

        .st-emotion-cache-1gv5c5a p {
            word-break: break-word;
            margin-bottom: 0px;
            font-size: 25px;
        }
    
        </style>
    """

def profile():
    return """
<style>
*{
margin: 0px;
padding: 0px;
box-sizing: border-box;
font-family: 'Manrope', sans-serif;
list-style-type: none;
text-decoration: none;
}

.my_courses_details{
  padding: 50px;
  border-right:2px solid #f0f0f0;
}
.welcome-content{
  color: #2DD4BF;
  font-size: 18px;
  font-weight: 400;
  line-height: normal;
  letter-spacing: 0.9px;
}
.my_course_title{
  padding-top: 30px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.my_course_title h1{
  color: #ffffff;
  font-size: 30px;
  font-weight: 700;
  line-height: normal;
}

</style>

"""

def letterprogress():
    return """
<style>
.my_course_details{
  width: 100%;
  display: grid;
  grid-template-columns: repeat(2, 400px);
  gap: 30px;
  padding-top: 30px;
  stroke
}
.my_course_details .course-container{
  width: 350px;
  height: 200px;
  border-radius: 20px;
  padding: 15px;
}
.course-container.letter{
  background: linear-gradient(135deg, #0D9488 0%, #0369A1 100%);
  box-shadow: 0px 4px 24px rgba(13, 148, 136, 0.35);
}
.course-container.words{
  background: linear-gradient(135deg, #0284C7 0%, #4F46E5 100%);
  box-shadow: 0px 4px 24px rgba(2, 132, 199, 0.35);
}

.my_course_details .circle{
    stroke-dashoffset:"300";
}

.circular-progress-container {
  position: relative;
  width: 52px;
  height: 52px;
}

.circular-progress-container .circle{
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.circular-progress-container .circle circle{
  cx: 26px;
  cy: 26px;
  r: 24px;
}

.circular-progress-container .progress-text {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-family: Arial, sans-serif;
  font-size: 12px;
  color: #ffffff;
}
</style>
"""
