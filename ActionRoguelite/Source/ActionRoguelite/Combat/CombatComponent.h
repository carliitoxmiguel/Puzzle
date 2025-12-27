// Copyright 2024, MyCompany, All rights reserved.

#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "CombatComponent.generated.h"

// Delegate for broadcasting when an enemy is hit, useful for triggering effects like Hit Stop
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnEnemyHit, AActor*, HitActor);

UCLASS( ClassGroup=(Custom), meta=(BlueprintSpawnableComponent) )
class ACTIONROGUELITE_API UCombatComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    // Sets default values for this component's properties
    UCombatComponent();

protected:
    // Called when the game starts
    virtual void BeginPlay() override;

public:
    // Called every frame
    virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;

    // --- Public Functions for Attacks ---

    /**
     * @brief Executes the primary attack. (e.g., a quick sword slash)
     */
    UFUNCTION(BlueprintCallable, Category = "Combat")
    void PrimaryAttack();

    /**
     * @brief Executes the secondary attack, often with a cooldown. (e.g., a heavy swing)
     */
    UFUNCTION(BlueprintCallable, Category = "Combat")
    void SecondaryAttack();

    /**
     * @brief Executes the special attack, usually consuming a resource. (e.g., a magic spell)
     */
    UFUNCTION(BlueprintCallable, Category = "Combat")
    void SpecialAttack();


    // --- Gameplay Effect Triggers ---

    /**
     * @brief Triggers a "Hit Stop" effect for a short duration.
     * @param Duration How long the time dilation should last.
     */
    UFUNCTION(BlueprintCallable, Category = "Combat|Effects")
    void TriggerHitStop(float Duration = 0.1f);

    /**
     * @brief Triggers a "Screen Shake" effect.
     * @param Intensity The magnitude of the shake.
     */
    UFUNCTION(BlueprintCallable, Category = "Combat|Effects")
    void TriggerScreenShake(float Intensity = 1.0f);


    // --- Public Delegates ---

    UPROPERTY(BlueprintAssignable, Category = "Combat|Events")
    FOnEnemyHit OnEnemyHit;


protected:
    // --- Cooldown Properties ---

    UPROPERTY(EditDefaultsOnly, Category = "Combat|Cooldowns")
    float SecondaryAttackCooldown;

    bool bIsSecondaryAttackOnCooldown;
    FTimerHandle SecondaryAttackCooldownTimerHandle;

    // Function to be called when the secondary attack cooldown finishes
    void OnSecondaryAttackCooldownFinished();

    // Resets global time dilation back to 1.0
    void ResetTimeDilation();
};
