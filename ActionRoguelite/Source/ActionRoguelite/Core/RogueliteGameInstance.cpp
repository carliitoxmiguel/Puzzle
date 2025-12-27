// Copyright 2024, MyCompany, All rights reserved.

#include "Core/RogueliteGameInstance.h"
#include "Database/DatabaseManager.h"
#include "Logging/LogMacros.h"

URogueliteGameInstance::URogueliteGameInstance()
{
    DatabaseManager = nullptr;
}

void URogueliteGameInstance::Init()
{
    Super::Init();

    // Create and initialize the Database Manager
    DatabaseManager = NewObject<UDatabaseManager>();
    if (DatabaseManager)
    {
        // Try to open a connection to the game's database.
        // If WITH_SQLITE is 0, this will just log a warning.
        // If it's 1, it will attempt a real connection.
        DatabaseManager->OpenConnection("GameData.db");

        // Example of creating a table (if it doesn't exist)
        FString CreateTableQuery = TEXT("CREATE TABLE IF NOT EXISTS PlayerProgression (id INTEGER PRIMARY KEY, currency INTEGER NOT NULL);");
        DatabaseManager->ExecuteQuery(CreateTableQuery);
    }
    else
    {
        UE_LOG(LogTemp, Error, TEXT("Failed to create DatabaseManager."));
    }
}

void URogueliteGameInstance::Shutdown()
{
    // Clean up the database connection when the game instance is shut down
    if (DatabaseManager)
    {
        DatabaseManager->CloseConnection();
    }

    Super::Shutdown();
}
