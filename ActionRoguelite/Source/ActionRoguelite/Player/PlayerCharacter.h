// Copyright 2024, MyCompany, All rights reserved.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "PlayerCharacter.generated.h"

// Forward declare the CombatComponent
class UCombatComponent;

UCLASS()
class ACTIONROGUELITE_API APlayerCharacter : public ACharacter
{
    GENERATED_BODY()

public:
    // Sets default values for this character's properties
    APlayerCharacter();

protected:
    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

public:
    // Called every frame
    virtual void Tick(float DeltaTime) override;

    // Called to bind functionality to input
    virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

    // --- Movement ---
    void MoveForward(float Value);
    void MoveRight(float Value);

    // --- Dash ---
    void StartDash();
    void StopDash();

protected:
    // Reference to the combat component, attached to this character
    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Combat")
    UCombatComponent* CombatComponent;

    // --- Dash Properties ---
    UPROPERTY(EditDefaultsOnly, Category = "Dash")
    float DashSpeed;

    UPROPERTY(EditDefaultsOnly, Category = "Dash")
    float DashDuration;

    // Stores the default movement speed of the character, set at BeginPlay
    float DefaultWalkSpeed;

    bool bIsDashing;
    FTimerHandle DashTimerHandle;

public:
    /**
     * @brief Reduces the player's health by a given amount.
     * @param DamageAmount The amount of damage to apply.
     */
    UFUNCTION(BlueprintCallable, Category = "Attributes")
    void TakeDamage(float DamageAmount);

protected:
    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "Attributes")
    float MaxHealth;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Attributes")
    float CurrentHealth;
};
