// Copyright 2024, MyCompany, All rights reserved.

#include "Combat/CombatComponent.h"
#include "GameFramework/Actor.h"
#include "Kismet/GameplayStatics.h"
#include "TimerManager.h"
#include "Kismet/KismetSystemLibrary.h" // Required for SphereTrace
#include "Enemies/BaseEnemy.h"          // Required for the damage system

// For logging purposes
#include "Logging/LogMacros.h"
DEFINE_LOG_CATEGORY_STATIC(LogCombatComponent, Log, All);

// Sets default values for this component's properties
UCombatComponent::UCombatComponent()
{
    // Set this component to be initialized when the game starts, and to be ticked every frame.
    PrimaryComponentTick.bCanEverTick = true;

    // Default cooldown values
    SecondaryAttackCooldown = 2.0f;
    bIsSecondaryAttackOnCooldown = false;
}

// Called when the game starts
void UCombatComponent::BeginPlay()
{
    Super::BeginPlay();
}

// Called every frame
void UCombatComponent::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
    Super::TickComponent(DeltaTime, TickType, ThisTickFunction);
}

void UCombatComponent::PrimaryAttack()
{
    UE_LOG(LogCombatComponent, Log, TEXT("%s performed Primary Attack."), *GetOwner()->GetName());

    // Get the owner actor (the character)
    AActor* Owner = GetOwner();
    if (!Owner) return;

    // Define the parameters for the sphere trace
    FVector StartLocation = Owner->GetActorLocation();
    FVector EndLocation = StartLocation; // For a simple overlap check, start and end are the same
    float SphereRadius = 150.0f; // The reach of the attack
    TArray<TEnumAsByte<EObjectTypeQuery>> ObjectTypes;
    ObjectTypes.Add(UEngineTypes::ConvertToObjectType(ECollisionChannel::ECC_Pawn)); // We only want to hit pawns
    TArray<AActor*> ActorsToIgnore;
    ActorsToIgnore.Add(Owner); // Don't hit ourselves
    TArray<FHitResult> HitResults;

    // Perform the sphere trace
    bool bHit = UKismetSystemLibrary::SphereTraceMultiForObjects(
        GetWorld(),
        StartLocation,
        EndLocation,
        SphereRadius,
        ObjectTypes,
        false, // bTraceComplex
        ActorsToIgnore,
        EDrawDebugTrace::ForDuration, // For debugging, draws the sphere
        HitResults,
        true // bIgnoreSelf
    );

    if (bHit)
    {
        for (const FHitResult& Hit : HitResults)
        {
            ABaseEnemy* HitEnemy = Cast<ABaseEnemy>(Hit.GetActor());
            if (HitEnemy)
            {
                // If the hit actor is an enemy, apply damage
                float DamageAmount = 25.0f; // Example damage value
                HitEnemy->TakeDamage(DamageAmount);

                // Also trigger the gameplay effects
                OnEnemyHit.Broadcast(Hit.GetActor());
                TriggerHitStop();
                TriggerScreenShake();
            }
        }
    }
}

void UCombatComponent::SecondaryAttack()
{
    if (bIsSecondaryAttackOnCooldown)
    {
        UE_LOG(LogCombatComponent, Log, TEXT("Secondary Attack is on cooldown."));
        return;
    }

    UE_LOG(LogCombatComponent, Log, TEXT("%s performed Secondary Attack."), *GetOwner()->GetName());

    // Start cooldown
    bIsSecondaryAttackOnCooldown = true;
    GetWorld()->GetTimerManager().SetTimer(
        SecondaryAttackCooldownTimerHandle,
        this,
        &UCombatComponent::OnSecondaryAttackCooldownFinished,
        SecondaryAttackCooldown,
        false
    );

    // --- Logic for attack would go here ---
}

void UCombatComponent::SpecialAttack()
{
    UE_LOG(LogCombatComponent, Log, TEXT("%s performed Special Attack."), *GetOwner()->GetName());
    // --- Logic for special attack would go here ---
}

void UCombatComponent::TriggerHitStop(float Duration)
{
    UE_LOG(LogCombatComponent, Log, TEXT("Triggering Hit Stop for %f seconds."), Duration);
    UGameplayStatics::SetGlobalTimeDilation(GetWorld(), 0.1f); // Slow down time

    // Use a timer to reset time dilation back to normal after the specified duration
    FTimerHandle ResetTimerHandle;
    GetWorld()->GetTimerManager().SetTimer(
        ResetTimerHandle,
        this,
        &UCombatComponent::ResetTimeDilation,
        Duration,
        false
    );
}

void UCombatComponent::ResetTimeDilation()
{
    UGameplayStatics::SetGlobalTimeDilation(GetWorld(), 1.0f);
}

void UCombatComponent::TriggerScreenShake(float Intensity)
{
    UE_LOG(LogCombatComponent, Log, TEXT("Triggering Screen Shake with intensity %f."), Intensity);
    // This would typically be handled by playing a CameraShake blueprint
    // UGameplayStatics::PlayWorldCameraShake(...);
}

void UCombatComponent::OnSecondaryAttackCooldownFinished()
{
    bIsSecondaryAttackOnCooldown = false;
    UE_LOG(LogCombatComponent, Log, TEXT("Secondary Attack cooldown finished."));
}
