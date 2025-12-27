// Copyright 2024, MyCompany, All rights reserved.

#include "Database/DatabaseManager.h"
#include "Misc/Paths.h"
#include "HAL/PlatformFileManager.h"

#if WITH_SQLITE
#include "sqlite3.h"
#endif

// For logging purposes
#include "Logging/LogMacros.h"
DEFINE_LOG_CATEGORY_STATIC(LogDatabaseManager, Log, All);

UDatabaseManager::UDatabaseManager()
{
#if WITH_SQLITE
    DB = nullptr;
#endif
}

UDatabaseManager::~UDatabaseManager()
{
#if WITH_SQLITE
    CloseConnection();
#endif
}

bool UDatabaseManager::OpenConnection(const FString& DatabaseName)
{
#if WITH_SQLITE
    if (DB)
    {
        CloseConnection();
    }
    FString DatabasePath = FPaths::ProjectContentDir() + DatabaseName;
    UE_LOG(LogDatabaseManager, Log, TEXT("Attempting to open database at: %s"), *DatabasePath);
    if (sqlite3_open(TCHAR_TO_UTF8(*DatabasePath), &DB) == SQLITE_OK)
    {
        UE_LOG(LogDatabaseManager, Log, TEXT("Database connection successful."));
        return true;
    }
    UE_LOG(LogDatabaseManager, Warning, TEXT("Failed to open database: %s"), UTF8_TO_TCHAR(sqlite3_errmsg(DB)));
#else
    UE_LOG(LogDatabaseManager, Warning, TEXT("SQLite is not enabled for this build. OpenConnection() has no effect."));
#endif
    return false;
}

void UDatabaseManager::CloseConnection()
{
#if WITH_SQLITE
    if (DB)
    {
        sqlite3_close(DB);
        DB = nullptr;
        UE_LOG(LogDatabaseManager, Log, TEXT("Database connection closed."));
    }
#endif
}

bool UDatabaseManager::ExecuteQuery(const FString& Query)
{
#if WITH_SQLITE
    if (!DB)
    {
        UE_LOG(LogDatabaseManager, Warning, TEXT("Cannot execute query, database is not open."));
        return false;
    }
    char* ErrorMessage = nullptr;
    if (sqlite3_exec(DB, TCHAR_TO_UTF8(*Query), NULL, 0, &ErrorMessage) == SQLITE_OK)
    {
        UE_LOG(LogDatabaseManager, Log, TEXT("Query executed successfully: %s"), *Query);
        return true;
    }
    UE_LOG(LogDatabaseManager, Warning, TEXT("Query failed: %s. Error: %s"), *Query, UTF8_TO_TCHAR(ErrorMessage));
    sqlite3_free(ErrorMessage);
#else
    UE_LOG(LogDatabaseManager, Warning, TEXT("SQLite is not enabled for this build. ExecuteQuery() has no effect."));
#endif
    return false;
}

bool UDatabaseManager::ExecuteSelect(const FString& Query, TArray<TMap<FString, FString>>& OutResults)
{
#if WITH_SQLITE
    if (!DB)
    {
        UE_LOG(LogDatabaseManager, Warning, TEXT("Cannot execute select, database is not open."));
        return false;
    }
    OutResults.Empty();
    sqlite3_stmt* Statement;
    if (sqlite3_prepare_v2(DB, TCHAR_TO_UTF8(*Query), -1, &Statement, NULL) == SQLITE_OK)
    {
        int32 ColumnCount = sqlite3_column_count(Statement);
        while (sqlite3_step(Statement) == SQLITE_ROW)
        {
            TMap<FString, FString> Row;
            for (int32 i = 0; i < ColumnCount; ++i)
            {
                FString ColumnName = FString(UTF8_TO_TCHAR(sqlite3_column_name(Statement, i)));
                FString ColumnValue = FString(UTF8_TO_TCHAR((const char*)sqlite3_column_text(Statement, i)));
                Row.Add(ColumnName, ColumnValue);
            }
            OutResults.Add(Row);
        }
        sqlite3_finalize(Statement);
        UE_LOG(LogDatabaseManager, Log, TEXT("SELECT query executed successfully, returned %d rows."), OutResults.Num());
        return true;
    }
    UE_LOG(LogDatabaseManager, Warning, TEXT("SELECT query failed: %s. Error: %s"), *Query, UTF8_TO_TCHAR(sqlite3_errmsg(DB)));
#else
    UE_LOG(LogDatabaseManager, Warning, TEXT("SQLite is not enabled for this build. ExecuteSelect() has no effect."));
    OutResults.Empty();
#endif
    return false;
}
