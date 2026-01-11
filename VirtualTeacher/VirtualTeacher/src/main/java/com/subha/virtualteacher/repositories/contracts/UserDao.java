package com.subha.virtualteacher.repositories.contracts;

import com.subha.virtualteacher.models.FilterOptionsUsers;
import com.subha.virtualteacher.models.Role;
import com.subha.virtualteacher.models.User;
import com.subha.virtualteacher.models.dtos.GradedUserDtoOut;

import java.util.List;

public interface UserDao {

    User get(int id);

    User get(String email);

    List<User> getAll(FilterOptionsUsers filterOptionsUsers);

    boolean emailExists(String email);

    void create(User user);

    void update(User user);

    void delete(int id);

    Role getRole(String roleType);

    List<Role> getRoles();
    List<GradedUserDtoOut> getStudentsByLectureId(int lectureId);
}
