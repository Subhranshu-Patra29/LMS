package com.subha.virtualteacher.repositories.contracts;

import com.subha.virtualteacher.models.Topic;

import java.util.List;

public interface TopicDao {
    List<Topic> getAll();
    Topic getById( int id );

}
