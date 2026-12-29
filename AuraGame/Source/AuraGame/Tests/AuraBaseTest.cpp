// Copyright Epic Games, Inc. All Rights Reserved.

#include "Misc/AutomationTest.h"
#include "AuraGameCharacter.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/Character.h"
#include "GameFramework/SpringArmComponent.h"
#include "Modules/ModuleManager.h"

#if WITH_DEV_AUTOMATION_TESTS

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FAuraBaseModuloTest, "Aura.Base.ModuloEPersonaggio", EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter)

bool FAuraBaseModuloTest::RunTest(const FString& Parameters)
{
	// Il modulo del gioco deve essere caricato.
	TestTrue(TEXT("Il modulo AuraGame e' caricato"), FModuleManager::Get().IsModuleLoaded(TEXT("AuraGame")));

	// La classe del personaggio si trova dal suo percorso e deriva da ACharacter.
	UClass* ClassePersonaggio = FindObject<UClass>(nullptr, TEXT("/Script/AuraGame.AuraGameCharacter"));
	if (!TestNotNull(TEXT("La classe /Script/AuraGame.AuraGameCharacter esiste"), ClassePersonaggio))
	{
		return false;
	}
	TestTrue(TEXT("La classe del personaggio deriva da ACharacter"), ClassePersonaggio->IsChildOf(ACharacter::StaticClass()));

	// La classe e' astratta: uso l'oggetto predefinito, senza crearne una copia.
	const AAuraGameCharacter* PersonaggioPredefinito = Cast<AAuraGameCharacter>(ClassePersonaggio->GetDefaultObject());
	if (!TestNotNull(TEXT("L'oggetto predefinito del personaggio esiste"), PersonaggioPredefinito))
	{
		return false;
	}
	TestNotNull(TEXT("L'oggetto predefinito ha il braccio della telecamera"), PersonaggioPredefinito->GetCameraBoom());
	TestNotNull(TEXT("L'oggetto predefinito ha la telecamera di inseguimento"), PersonaggioPredefinito->GetFollowCamera());

	return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
