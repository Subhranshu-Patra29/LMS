package com.subha.virtualteacher.utilities.mappers;

import com.subha.virtualteacher.models.CourseDescription;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.stereotype.Component;

import java.sql.ResultSet;
import java.sql.SQLException;



@Component
public class CourseDescriptionMapper implements RowMapper<CourseDescription> {

    @Override
    public CourseDescription mapRow(ResultSet rs, int rowNum) throws SQLException {
        CourseDescription courseDescription = new CourseDescription();
        courseDescription.setCourseId(rs.getInt("course_id"));
        courseDescription.setDescription(rs.getString("description"));

        return courseDescription;
    }
}

