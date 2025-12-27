// Copyright 2024, MyCompany, All rights reserved.

#pragma once

#include "CoreMinimal.h"
#include "Engine/GameInstance.h"
#include "RogueliteGameInstance.generated.h"

class UDatabaseManager;

/**
 * A persistent game instance class for the Action Roguelite.
 * This is the ideal place to manage game-wide systems like the database.
 */
UCLASS()
class ACTIONROGUELITE_API URogueliteGameInstance : public UGameInstance
{
    GENERATED_BODY()

public:
    URogueliteGameInstance();

    virtual void Init() override;
    virtual void Shutdown() override;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Database")
    UDatabaseManager* DatabaseManager;
};
