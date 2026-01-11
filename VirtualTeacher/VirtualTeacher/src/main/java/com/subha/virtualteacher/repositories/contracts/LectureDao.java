package com.subha.virtualteacher.repositories.contracts;

import com.subha.virtualteacher.models.Lecture;

import java.util.List;
import java.util.Optional;

public interface LectureDao {

    Lecture get(int id);

    List<Lecture> getAllByCourseId(int courseId);

    int create(Lecture lecture);

    void update(Lecture lecture);

    int delete(int lectureId);

    Optional<String> getAssignmentUrl(int lectureId);

    boolean isAssignmentExist(int lectureId);
}

