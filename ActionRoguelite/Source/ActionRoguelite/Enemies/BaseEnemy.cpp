// Copyright 2024, MyCompany, All rights reserved.

#include "Enemies/BaseEnemy.h"
#include "Combat/CombatComponent.h"
#include "Logging/LogMacros.h"
#include "AIController.h"
#include "Kismet/GameplayStatics.h"

DEFINE_LOG_CATEGORY_STATIC(LogBaseEnemy, Log, All);

// Sets default values
ABaseEnemy::ABaseEnemy()
{
    // Set this character to call Tick() every frame.
    PrimaryActorTick.bCanEverTick = true;

    // Create and attach the combat component
    CombatComponent = CreateDefaultSubobject<UCombatComponent>(TEXT("CombatComponent"));

    // Initialize attributes
    MaxHealth = 100.0f;
    CurrentHealth = MaxHealth;
}

// Called when the game starts or when spawned
void ABaseEnemy::BeginPlay()
{
    Super::BeginPlay();

    // Ensure health is set to max at the beginning
    CurrentHealth = MaxHealth;
}

// Called every frame
void ABaseEnemy::Tick(float DeltaTime)
{
    Super::Tick(DeltaTime);

    // Update AI logic each frame
    UpdateAI();
}

void ABaseEnemy::UpdateAI()
{
    // Get the AI Controller for this enemy
    AAIController* AIController = Cast<AAIController>(GetController());
    if (!AIController)
    {
        return;
    }

    // Get the player character's location
    APawn* PlayerPawn = UGameplayStatics::GetPlayerPawn(GetWorld(), 0);
    if (!PlayerPawn)
    {
        return;
    }
    FVector PlayerLocation = PlayerPawn->GetActorLocation();

    float DistanceToPlayer = FVector::Dist(GetActorLocation(), PlayerLocation);
    float AttackRange = 150.0f; // Must be similar to the player's attack range

    if (DistanceToPlayer <= AttackRange)
    {
        // Stop moving and attack the player
        AIController->StopMovement();
        TelegraphAttack(); // This is a Blueprint event, can be used for visual effects

        // A simple delay before attacking could be added here with a timer
        if (CombatComponent)
        {
            CombatComponent->PrimaryAttack();
        }
    }
    else
    {
        // Move the enemy towards the player if not in range
        AIController->MoveToLocation(PlayerLocation, 100.0f, true, true);
    }
}

void ABaseEnemy::TakeDamage(float DamageAmount)
{
    CurrentHealth -= DamageAmount;
    UE_LOG(LogBaseEnemy, Log, TEXT("%s took %f damage. Current health: %f"), *GetName(), DamageAmount, CurrentHealth);

    if (CurrentHealth <= 0.0f)
    {
        UE_LOG(LogBaseEnemy, Log, TEXT("%s has been defeated."), *GetName());
        // For now, "death" is simply destroying the actor.
        // In a real game, this would trigger animations, loot drops, etc.
        Destroy();
    }
}
