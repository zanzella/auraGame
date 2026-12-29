// Copyright Epic Games, Inc. All Rights Reserved.
// Use of this file is governed by the Unreal Engine End User License Agreement in LICENSE.txt (https://www.unrealengine.com/eula), unless a custom license from Epic governs your use.

using UnrealBuildTool;

public class AuraGame : ModuleRules
{
	public AuraGame(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"AIModule",
			"StateTreeModule",
			"GameplayStateTreeModule",
			"UMG",
			"Slate"
		});

		PrivateDependencyModuleNames.AddRange(new string[] { });

		PublicIncludePaths.AddRange(new string[] {
			"AuraGame",
			"AuraGame/Variant_Platforming",
			"AuraGame/Variant_Platforming/Animation",
			"AuraGame/Variant_Combat",
			"AuraGame/Variant_Combat/AI",
			"AuraGame/Variant_Combat/Animation",
			"AuraGame/Variant_Combat/Gameplay",
			"AuraGame/Variant_Combat/Interfaces",
			"AuraGame/Variant_Combat/UI",
			"AuraGame/Variant_SideScrolling",
			"AuraGame/Variant_SideScrolling/AI",
			"AuraGame/Variant_SideScrolling/Gameplay",
			"AuraGame/Variant_SideScrolling/Interfaces",
			"AuraGame/Variant_SideScrolling/UI"
		});

		// Uncomment if you are using Slate UI
		// PrivateDependencyModuleNames.AddRange(new string[] { "Slate", "SlateCore" });

		// Uncomment if you are using online features
		// PrivateDependencyModuleNames.Add("OnlineSubsystem");

		// To include OnlineSubsystemSteam, add it to the plugins section in your uproject file with the Enabled attribute set to true
	}
}
