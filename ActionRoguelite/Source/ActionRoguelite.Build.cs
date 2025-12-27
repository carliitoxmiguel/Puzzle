// Copyright Epic Games, Inc. All Rights Reserved.

using UnrealBuildTool;
using System.IO;

public class ActionRoguelite : ModuleRules
{
    public ActionRoguelite(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

        PublicDependencyModuleNames.AddRange(new string[] { "Core", "CoreUObject", "Engine", "InputCore", "AIModule" });

        PrivateDependencyModuleNames.AddRange(new string[] {  });

        // --- SQLite Integration ---
        // To enable SQLite, you must:
        // 1. Download the SQLite amalgamation source (sqlite3.c, sqlite3.h).
        // 2. Create a "ThirdParty/SQLite" directory within this module's folder.
        // 3. Add the downloaded source files to that directory.
        // 4. Uncomment the following lines to include the library and enable the code.

        // bool bWithSqlite = true;
        // if (bWithSqlite)
        // {
        //     PublicIncludePaths.Add(Path.Combine(ModuleDirectory, "ThirdParty/SQLite"));
        //     PrivateDefinitions.Add("WITH_SQLITE=1");
        // }
    }
}
