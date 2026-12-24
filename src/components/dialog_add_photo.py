# import streamlit as st
# from src.database.db import enroll_student_to_subject
# from src.database.config import supabase
# from PIL import Image

# import time



# @st.dialog("Capture or upload photos")
# def add_photos_dialog(subject_id):

#     # Initialize attendance images
#     if "attendance_images" not in st.session_state:
#         st.session_state.attendance_images = []

#     st.write("Add classroom photos to scan for attendance")


#   #t1, t2 = st.tabs(2)
#   t1, t2 = st.coloums(2)
#   with t1:
#     type_camera = "primary" if st.session_state.photo_tab == 'camera' else "tertiary"
#     if st.button("Camera", type=type_camera, width='stretch'):
#       st.session_state.photo_tab = 'camera'


#   with t2:
#     type_upload = "primary" if st.session_state.photo_tab == 'upload' else "tertiary"
#     if st.button("Upload photos", type=type_upload, width='stretch'):
#       st.session_state.photo_tab = 'upload'



#   if st.session_state.photo_tab == 'camera':
#     can_photo = st.camera_input("Take Snapshot", key="dialog_cam")
#     if can_photo:
#       st.session_state.attendance_images.append(Image.open(can_photo))
#       st.toast("Photo Captured", icon="✅")
#       st.rerun()

#   if st.session_state.photo_tab == 'upload':
#     uploaded_files = st.file_uploader("Upload Photos", type=["jpg", "jpeg", "png"], accept_multiple_files=True, key="dialog_upload")

#     if uploaded_files:
#       for f in uploaded_files:
#         st.session_state.attendance_images.append(Image.open(f))

#       st.toast("Photos Uploaded")
#       st.rerun()

#   st.divider()
#   if st.button("Done", type="primary", icon=":material/done:", width="stretch"):
    
#     st.rerun()



# import streamlit as st
# from src.database.db import enroll_student_to_subject
# from src.database.config import supabase
# from PIL import Image
# import time


# @st.dialog("Capture or upload photos")
# def add_photos_dialog(subject_id):

#     # Initialize session state
#     if "attendance_images" not in st.session_state:
#         st.session_state.attendance_images = []

#     if "photo_tab" not in st.session_state:
#         st.session_state.photo_tab = "camera"

#     st.write("Add classroom photos to scan for attendance")

#     t1, t2 = st.columns(2)

#     with t1:
#         can_photo = st.camera_input(
#             "Take Snapshot",
#             key="dialog_cam"
#         )

#         if can_photo:
#             st.session_state.attendance_images.append(
#                 Image.open(can_photo).copy()
#             )
#             st.toast("Photo Captured", icon="✅")
#             st.rerun()

#     with t2:
#         uploaded_files = st.file_uploader(
#             "Upload Photos",
#             type=["jpg", "jpeg", "png"],
#             accept_multiple_files=True,
#             key="dialog_upload"
#         )

#         if uploaded_files:
#             for f in uploaded_files:
#                 st.session_state.attendance_images.append(
#                     Image.open(f).copy()
#                 )

#             st.toast("Photos Uploaded", icon="✅")
#             st.rerun()

#     st.divider()

#     st.write(
#         f"Total photos added: {len(st.session_state.attendance_images)}"
#     )

#     if st.button(
#         "Done",
#         type="primary",
#         icon=":material/done:",
#         width="stretch"
#     ):
#         st.rerun()



import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
from PIL import Image

import time


@st.dialog("Capture or upload photos")
def add_photos_dialog(subject_id):

    st.write("Add classroom photos to scan for attendance")
    # Initialize attendance images
    # if "attendance_images" not in st.session_state:
    #     st.session_state.attendance_images = []

    # Initialize photo tab
    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = "camera"

    # st.write("Add classroom photos to scan for attendance")

    # Tabs
    # t1, t2 = st.tabs(2)
    t1 , t2 = st.columns(2)

    with t1:
        type_camera = "primary" if st.session_state.photo_tab == 'camera' else "tertiary"

        if st.button("Camera", type=type_camera, width='stretch'):
            st.session_state.photo_tab = 'camera'
            

    with t2:
        type_upload = "primary" if st.session_state.photo_tab == 'upload' else "tertiary"

        if st.button("Upload photos", type=type_upload, width='stretch'):
            st.session_state.photo_tab = 'upload'
            

    if st.session_state.photo_tab == 'camera':
        can_photo = st.camera_input("Take Snapshot", key="dialog_cam")

        if can_photo:
            st.session_state.attendance_image.append(
                Image.open(can_photo)
            )
            st.toast("Photo Captured", icon="✅")
            st.rerun()

    if st.session_state.photo_tab == 'upload':
        uploaded_files = st.file_uploader(
            "Upload Photos",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            key="dialog_upload"
        )

        if uploaded_files:
            for f in uploaded_files:
                st.session_state.attendance_image.append(
                    Image.open(f)
                )

            #st.toast("Photos Uploaded")
            #st.rerun()
            st.toast("Photos Uploaded", icon="✅")
            st.rerun()

           

    st.divider()
  
    if st.button("Done", type="primary", icon=":material/done:", width='stretch'):
        st.rerun()




