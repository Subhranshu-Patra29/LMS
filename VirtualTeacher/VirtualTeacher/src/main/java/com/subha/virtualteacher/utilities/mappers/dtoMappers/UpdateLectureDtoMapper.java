package com.subha.virtualteacher.utilities.mappers.dtoMappers;

import com.subha.virtualteacher.models.Lecture;
import com.subha.virtualteacher.models.dtos.UpdateLectureDto;
import org.springframework.stereotype.Component;

@Component
public class UpdateLectureDtoMapper {
    public Lecture dtoToObject(UpdateLectureDto updateLectureDto){
        Lecture lecture = new Lecture();
        lecture.setDescription(updateLectureDto.getDescription());
        lecture.setTitle(updateLectureDto.getTitle());
        lecture.setVideoUrl(updateLectureDto.getVideoUrl().replace("watch?v=","embed/"));
       return lecture;
    }
    public UpdateLectureDto objectToDto(Lecture lecture){
        UpdateLectureDto updateLectureDto = new UpdateLectureDto();
        updateLectureDto.setTitle(lecture.getTitle());
        updateLectureDto.setVideoUrl(lecture.getVideoUrl());
        updateLectureDto.setDescription(lecture.getDescription());
        updateLectureDto.setAssignment(null);
        return updateLectureDto;
    }

}
