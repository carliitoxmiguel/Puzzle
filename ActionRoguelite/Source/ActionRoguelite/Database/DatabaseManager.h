// Copyright 2024, MyCompany, All rights reserved.

#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "DatabaseManager.generated.h"

// --- SQLite Integration ---
// To enable SQLite, you must:
// 1. Download the SQLite amalgamation source (sqlite3.c, sqlite3.h).
// 2. Create a "ThirdParty/SQLite" directory in this module.
// 3. Add the source files to that directory.
// 4. Update the ActionRoguelite.Build.cs file to include the ThirdParty path.
// 5. Add "WITH_SQLITE=1" to the PrivateDefinitions in the Build.cs file.

#if WITH_SQLITE
// Forward declare sqlite3 struct
struct sqlite3;
#endif

/**
 * Manages all SQLite database operations.
 * This class is intended to be a singleton, accessible from the GameInstance.
 */
UCLASS()
class ACTIONROGUELITE_API UDatabaseManager : public UObject
{
    GENERATED_BODY()

public:
    UDatabaseManager();
    ~UDatabaseManager();

    /**
     * @brief Initializes the database connection.
     * @param DatabaseName The name of the database file.
     * @return True if the connection was successful, false otherwise.
     */
    bool OpenConnection(const FString& DatabaseName);

    /**
     * @brief Closes the database connection.
     */
    void CloseConnection();

    /**
     * @brief Executes a given SQL query.
     * @param Query The SQL query to execute.
     * @return True if the query executed successfully, false otherwise.
     */
    bool ExecuteQuery(const FString& Query);

    /**
     * @brief Executes a SELECT query and returns the results.
     * @param Query The SELECT query to execute.
     * @param OutResults An array of maps, where each map represents a row (column name -> value).
     * @return True if the query was successful, false otherwise.
     */
    bool ExecuteSelect(const FString& Query, TArray<TMap<FString, FString>>& OutResults);

private:
#if WITH_SQLITE
    // Pointer to the SQLite database connection object.
    sqlite3* DB;
#endif
};
