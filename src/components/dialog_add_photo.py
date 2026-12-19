import streamlit as st
from PIL import Image


@st.dialog("Capture or upload photos")
def add_photos_dialog():

    st.write('Add classroom photos to scan for attendance')

    st.session_state.setdefault('attendance_images', [])
    st.session_state.setdefault('processed_photo_ids', set())

    if 'photo_tab' not in st.session_state:
        st.session_state.photo_tab = 'camera'

    t1, t2 = st.columns(2)

    with t1:
        type_camera = "primary" if st.session_state.photo_tab == 'camera' else 'tertiary'
        if st.button('Camera', type=type_camera, width='stretch'):
            if st.session_state.photo_tab != 'camera':
                st.session_state.photo_tab = 'camera'
                st.rerun(scope="fragment")

    with t2:
        type_upload = "primary" if st.session_state.photo_tab == 'upload' else 'tertiary'
        if st.button('Upload photos', type=type_upload, width='stretch'):
            if st.session_state.photo_tab != 'upload':
                st.session_state.photo_tab = 'upload'
                st.rerun(scope="fragment")

    if st.session_state.photo_tab == 'camera':
        cam_photo = st.camera_input('Take Snapshot', key='dialog_cam')
        if cam_photo and cam_photo.file_id not in st.session_state.processed_photo_ids:
            st.session_state.attendance_images.append(Image.open(cam_photo).convert('RGB'))
            st.session_state.processed_photo_ids.add(cam_photo.file_id)
            st.toast('Photo Captured')

    if st.session_state.photo_tab == 'upload':
        uploaded_files = st.file_uploader('Choose image files', type=['jpg', 'png', 'jpeg'], accept_multiple_files=True, key='dialog_upload')

        if uploaded_files:
            new_count = 0
            for f in uploaded_files:
                if f.file_id not in st.session_state.processed_photo_ids:
                    st.session_state.attendance_images.append(Image.open(f).convert('RGB'))
                    st.session_state.processed_photo_ids.add(f.file_id)
                    new_count += 1
            if new_count:
                st.toast(f'{new_count} photo(s) uploaded successfully')

    st.caption(f"Total photos added: {len(st.session_state.attendance_images)}")
    st.divider()
    if st.button('Done', type='primary', width='stretch'):
        st.rerun()