package com.subha.virtualteacher.services;

import com.subha.virtualteacher.models.Topic;
import com.subha.virtualteacher.repositories.contracts.TopicDao;
import com.subha.virtualteacher.services.contracts.TopicService;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class TopicServiceImpl implements TopicService {

    private final TopicDao topicDao;

    public TopicServiceImpl(TopicDao topicDao) {
        this.topicDao = topicDao;
    }

    public List<Topic> getAll(){
        return topicDao.getAll();
    }
}
