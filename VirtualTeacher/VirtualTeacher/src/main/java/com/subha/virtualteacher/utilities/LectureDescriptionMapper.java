package com.subha.virtualteacher.utilities;

import com.subha.virtualteacher.models.LectureDescription;
import org.springframework.jdbc.core.RowMapper;

import java.sql.ResultSet;
import java.sql.SQLException;

public class LectureDescriptionMapper implements RowMapper<LectureDescription> {

    @Override
    public LectureDescription mapRow(ResultSet rs, int rowNum) throws SQLException {
        LectureDescription lectureDescription = new LectureDescription();
        lectureDescription.setDescriptionId(rs.getInt("lecture_id"));
        lectureDescription.setDescription(rs.getString("description"));
        return lectureDescription;
    }
}
