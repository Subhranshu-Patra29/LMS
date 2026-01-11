package com.subha.virtualteacher.utilities;

import com.subha.virtualteacher.models.Lecture;
import com.subha.virtualteacher.models.LectureDescription;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class LectureMapper implements RowMapper<Lecture> {

    @Override
    public Lecture mapRow(ResultSet rs, int rowNum) throws SQLException {
        Lecture lecture = new Lecture();
        LectureDescription description = new LectureDescription();
        lecture.setId(rs.getInt("id"));
        lecture.setTitle(rs.getString("title"));
        lecture.setVideoUrl(rs.getString("video_url"));
        lecture.setAssignmentUrl(rs.getString("assignment_url"));
        lecture.setCourseId(rs.getInt("course_id"));
        description.setDescription(rs.getString("description"));
        description.setDescriptionId(rs.getInt("lecture_id"));
        lecture.setDescription(description);

        return lecture;
    }
}
