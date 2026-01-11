package com.subha.virtualteacher.services.contracts;

import com.subha.virtualteacher.models.ConfirmationToken;

public interface ConfirmationTokenService {

    void save(ConfirmationToken token);

    ConfirmationToken get(String token);

    void setConfirmedAt(String token);

    void delete(String token);
}
