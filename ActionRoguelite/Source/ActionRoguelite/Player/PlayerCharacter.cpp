// Copyright 2024, MyCompany, All rights reserved.

#include "Player/PlayerCharacter.h"
#include "Components/InputComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/Controller.h"
#include "TimerManager.h"
#include "Combat/CombatComponent.h" // Include the Combat Component header

// Sets default values
APlayerCharacter::APlayerCharacter()
{
    // Set this character to call Tick() every frame. You can turn this off to improve performance if you don't need it.
    PrimaryActorTick.bCanEverTick = true;

    // Initialize Dash properties
    DashSpeed = 2000.0f;
    DashDuration = 0.2f;
    bIsDashing = false;

    // Create and attach the combat component
    CombatComponent = CreateDefaultSubobject<UCombatComponent>(TEXT("CombatComponent"));

    // Initialize health
    MaxHealth = 100.0f;
    CurrentHealth = MaxHealth;
}

// Called when the game starts or when spawned
void APlayerCharacter::BeginPlay()
{
    Super::BeginPlay();

    // Store the default walk speed when the game begins
    DefaultWalkSpeed = GetCharacterMovement()->MaxWalkSpeed;
    // Ensure health is full at the start
    CurrentHealth = MaxHealth;
}

// Called every frame
void APlayerCharacter::Tick(float DeltaTime)
{
    Super::Tick(DeltaTime);
}

// Called to bind functionality to input
void APlayerCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
    Super::SetupPlayerInputComponent(PlayerInputComponent);

    // Bind movement axes
    PlayerInputComponent->BindAxis("MoveForward", this, &APlayerCharacter::MoveForward);
    PlayerInputComponent->BindAxis("MoveRight", this, &APlayerCharacter::MoveRight);

    // Bind dash action
    PlayerInputComponent->BindAction("Dash", IE_Pressed, this, &APlayerCharacter::StartDash);

    // Bind combat actions, which are handled by the CombatComponent
    PlayerInputComponent->BindAction("PrimaryAttack", IE_Pressed, CombatComponent, &UCombatComponent::PrimaryAttack);
}

void APlayerCharacter::MoveForward(float Value)
{
    if ((Controller != nullptr) && (Value != 0.0f) && !bIsDashing)
    {
        const FRotator Rotation = Controller->GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
        AddMovementInput(Direction, Value);
    }
}

void APlayerCharacter::MoveRight(float Value)
{
    if ((Controller != nullptr) && (Value != 0.0f) && !bIsDashing)
    {
        const FRotator Rotation = Controller->GetControlRotation();
        const FRotator YawRotation(0, Rotation.Yaw, 0);
        const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
        AddMovementInput(Direction, Value);
    }
}

void APlayerCharacter::StartDash()
{
    if (!bIsDashing)
    {
        bIsDashing = true;
        GetCharacterMovement()->MaxWalkSpeed = DashSpeed;
        GetWorld()->GetTimerManager().SetTimer(DashTimerHandle, this, &APlayerCharacter::StopDash, DashDuration, false);

        // Make character invincible during dash (logic would be added in a health component)
    }
}

void APlayerCharacter::StopDash()
{
    bIsDashing = false;
    GetCharacterMovement()->MaxWalkSpeed = DefaultWalkSpeed; // Reset to the stored default speed
    GetWorld()->GetTimerManager().ClearTimer(DashTimerHandle);
}

void APlayerCharacter::TakeDamage(float DamageAmount)
{
    CurrentHealth -= DamageAmount;
    UE_LOG(LogTemp, Log, TEXT("Player took %f damage. Current health: %f"), DamageAmount, CurrentHealth);

    if (CurrentHealth <= 0.0f)
    {
        UE_LOG(LogTemp, Log, TEXT("Player has been defeated."));
        // Handle player death (e.g., restart level, show game over screen)
        // For now, we can disable input and let the simulation run.
        APlayerController* PlayerController = Cast<APlayerController>(GetController());
        if (PlayerController)
        {
            DisableInput(PlayerController);
        }
    }
}
