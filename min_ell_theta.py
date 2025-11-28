def learn_theta(data, colors):
    # Find max of blues and min of reds
    max_blue = float('-inf')
    min_red = float('inf')
    
    for x, color in zip(data, colors):
        if color == 'blue':
            if x > max_blue:
                max_blue = x
        else: # red
            if x < min_red:
                min_red = x
                
    # Return average of the boundary
    return (max_blue + min_red) / 2

def compute_ell(data, colors, theta):
    loss = 0
    for x, color in zip(data, colors):
        if color == 'red':
            if x <= theta:
                loss += 1
        elif color == 'blue':
            if x > theta:
                loss += 1
    return float(loss)

def minimize_ell(data, colors):
    best_theta = 0.0
    min_loss = float('inf')
    
    # We can check theta at each data point.
    # To be safe regarding inequalities, we can check just slightly 
    # to the left or right, or the point itself.
    # Given L(theta) definition: Red <= theta is bad. Blue > theta is bad.
    
    # Try using each data point as a candidate theta
    candidates = data
    
    for theta in candidates:
        current_loss = compute_ell(data, colors, theta)
        if current_loss < min_loss:
            min_loss = current_loss
            best_theta = theta
            
    return float(best_theta)

def minimize_ell_sorted(data, colors):
    # Initial state: theta is to the far left (-infinity)
    # Loss = (Reds <= theta) + (Blues > theta)
    # Since theta < all data: Reds <= theta is 0. Blues > theta is total_blues.
    
    total_blues = colors.count('blue')
    current_loss = total_blues
    min_loss = total_blues
    best_theta = data[0] - 1.0 # Arbitrary value to left
    
    # Sweep through data
    # Note: data is sorted
    for i in range(len(data)):
        x = data[i]
        color = colors[i]
        
        # We assume we move theta from just left of x to just right of x
        # This effectively "processes" point x
        
        if color == 'blue':
            # Blue point moves from > theta to <= theta
            # Error condition (Blue > theta) is removed.
            current_loss -= 1
        else:
            # Red point moves from > theta to <= theta
            # Error condition (Red <= theta) is added.
            current_loss += 1
            
        # Check if this new position is better
        # We record the split point as the number we just passed
        if current_loss < min_loss:
            min_loss = current_loss
            best_theta = x
            
    return float(best_theta)