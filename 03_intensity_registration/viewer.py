import matplotlib.pyplot as plt
import numpy as np

class Viewer:
    def __init__(self, data):
        self.fig, self.ax = plt.subplots(layout='compressed')
        self.data = data
        self.dims = self.data.shape
        # self.fig_viewer = self
        self.fig.canvas.mpl_connect('button_press_event', self)
        self.set_position(np.array(self.dims)//2)
        # self.fig.show()

    def __call__(self, event):
        # print( 'click', event)
        # print('button pressed')
        if event.inaxes is None: return
      
        x, y = round(event.xdata), round(event.ydata)

        #
        if (x > (self.dims[0]-1)) and (y <= (self.dims[1]-1)): return # lower-right quadrant
          
        #
        if x < self.dims[0]:
          self.position[0] = x
        else:
          self.position[1] = x - self.dims[0]
        
        if y < self.dims[1]:
          self.position[1] = y
        else:
          self.position[2] = y -self.dims[1]
        
        print( f"  voxel index: {self.position}" )
        # print( f"  intensity: {self.data[*self.position]:.2f}" )

        self.draw()

    def draw(self):
        #
        # Layout on screen is like this:
        #
        #     ^            ^
        #  Z  |         Z  |
        #     |            |
        #     ----->        ---->  
        #       X             Y
        #     ^
        #  Y  |
        #     |
        #     ----->  
        #       X
        #
        
        # short names for variables
        dims = self.dims
        data = self.data
        position = self.position
        ax, fig = self.ax, self.fig
        
        # show images
        xySlice = data[:, :, position[2]]
        xzSlice = data[:, position[1], :]
        yzSlice = data[position[0], :, :]
        kwargs = dict(vmin=data.min(), vmax=data.max(), 
                      origin='lower', cmap='gray', picker=True)
        ax.clear()
        ax.imshow(xySlice.T, 
                  extent=(0, dims[0]-1, 0, dims[1]-1), 
                  **kwargs)
        ax.imshow(xzSlice.T, 
                  extent=(0, dims[0]-1, dims[1], dims[1]+dims[2]-1), 
                  **kwargs)
        ax.imshow(yzSlice.T, 
                  extent=(dims[0], dims[0]+dims[1]-1, dims[1], dims[1]+dims[2]-1), 
                  **kwargs)
        
        # draw crosshairs
        color = 'g'
        ax.plot((0, dims[0]-1), (position[1], position[1]), color)
        ax.plot((0, dims[0]+dims[1]-1), (dims[1]+position[2], dims[1]+position[2]), color)
        ax.plot((position[0], position[0]), (0, dims[1]+dims[2]-1), color)
        ax.plot((dims[0]+position[1], dims[0]+position[1]), (dims[1]+1, dims[1]+dims[2]-1), color)

        # eye candy
        ax.set(xlim=(1, dims[0]+dims[1]), ylim=(0, dims[1]+dims[2]))
        ax.text(dims[0] + dims[1]/2, dims[1]/2, 
                f"voxel index: {position}",  
                horizontalalignment='center', verticalalignment='center')
        #ax.text(dims[0] + dims[1]/2, dims[1]/4,         
        #        f"  intensity: {data[*position]:.2f}",
        #        horizontalalignment='center', verticalalignment='center')
        ax.axis(False)
        fig.canvas.draw_idle()

    def set_position(self, position):
        self.position = position
        self.draw()
